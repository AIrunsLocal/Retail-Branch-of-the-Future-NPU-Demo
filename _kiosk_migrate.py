"""Migrate the Power Platform kiosk app from old env -> new env.
Uses cached FOCI refresh token for the old tenant (no interactive MFA needed).
"""
import os, sys, json, base64, urllib.request, urllib.parse, urllib.error
import msal

FILES = r"C:\Users\rohenr\.copilot\session-state\83505c4d-fbe8-4835-82f6-424043139344\files"
RAW_TOKEN = os.path.join(FILES, ".old_tenant_token.json")
OLD_TENANT = "6eb1b1dd-d828-456a-b9cd-c5375e75115a"
CLIENT_ID = "1950a258-227b-4e31-a9cf-717495945fc2"  # Azure PowerShell, FOCI
OLD_ORG = "https://orgdf28000a.crm.dynamics.com"
NEW_ORG = "https://orga5d22543.crm.dynamics.com"
NEW_TENANT = "06fd087a-4afa-4dde-95db-144229abc79d"
APPID = "aedf8383-df29-f111-8342-002248357e0e"

_old_cache = os.path.join(FILES, ".old_tenant_token_cache.json")


def old_token(resource=OLD_ORG):
    scope = [resource.rstrip("/") + "/.default"]
    cache = msal.SerializableTokenCache()
    if os.path.exists(_old_cache):
        cache.deserialize(open(_old_cache).read())
    app = msal.PublicClientApplication(
        CLIENT_ID, authority=f"https://login.microsoftonline.com/{OLD_TENANT}",
        token_cache=cache)
    accts = app.get_accounts()
    if accts:
        r = app.acquire_token_silent(scope, account=accts[0])
        if r and "access_token" in r:
            if cache.has_state_changed:
                open(_old_cache, "w").write(cache.serialize())
            return r["access_token"]
    # bootstrap from raw refresh token
    rt = json.load(open(RAW_TOKEN))["refresh_token"]
    r = app.acquire_token_by_refresh_token(rt, scopes=scope)
    if "access_token" not in r:
        raise SystemExit("OLD AUTH FAILED: " + json.dumps(r)[:400])
    if cache.has_state_changed:
        open(_old_cache, "w").write(cache.serialize())
    return r["access_token"]


def _req(method, url, tok, body=None, headers=None, raw_body=None):
    h = {"Authorization": "Bearer " + tok, "Accept": "application/json",
         "OData-MaxVersion": "4.0", "OData-Version": "4.0"}
    if headers:
        h.update(headers)
    data = None
    if body is not None:
        data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    elif raw_body is not None:
        data = raw_body
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            return resp.status, resp.headers, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()


def get(org, path, tok):
    url = org + "/api/data/v9.2" + path
    s, h, raw = _req("GET", urllib.parse.quote(url, safe="/:?=&$(),'+@.~"), tok)
    if s >= 400:
        raise SystemExit(f"GET {path} -> {s}: {raw[:400]}")
    return json.loads(raw)


def post(org, path, tok, body):
    url = org + "/api/data/v9.2" + path
    s, h, raw = _req("POST", urllib.parse.quote(url, safe="/:?=&$(),'+@.~"), tok, body=body)
    return s, (json.loads(raw) if raw and raw[:1] in (b"{", b"[") else raw)


def new_token():
    sys.path.insert(0, os.path.join(os.getcwd(), "mcp-d365"))
    import server as s
    return s._get_token()


SOL = "kioskmig3"


def _export_old():
    tok = old_token()
    # publisher with prefix crcab
    pubs = get(OLD_ORG, "/publishers?$select=publisherid,uniquename,customizationprefix&$filter=customizationprefix eq 'crcab'", tok)
    pub = pubs["value"][0]
    print("publisher crcab:", pub["uniquename"], pub["publisherid"])
    # create solution (idempotent)
    ex = get(OLD_ORG, f"/solutions?$select=solutionid,uniquename&$filter=uniquename eq '{SOL}'", tok)
    if ex.get("value"):
        print("solution exists, reusing")
    else:
        s, r = post(OLD_ORG, "/solutions", tok, {
            "uniquename": SOL, "friendlyname": "Kiosk Migration",
            "version": "1.0.0.0",
            "publisherid@odata.bind": f"/publishers({pub['publisherid']})"})
        print("create solution:", s, str(r)[:150])
    # add ONLY crcab_queue table (metadataid) with subcomponents (forms/views)
    md = get(OLD_ORG, "/EntityDefinitions(LogicalName='crcab_queue')?$select=MetadataId", tok)
    s, r = post(OLD_ORG, "/AddSolutionComponent", tok, {
        "ComponentId": md["MetadataId"], "ComponentType": 1,
        "SolutionUniqueName": SOL,
        "AddRequiredComponents": True, "DoNotIncludeSubcomponents": False})
    print("add crcab_queue:", s, str(r)[:150])
    # export
    s, h, raw = _req("POST", OLD_ORG + "/api/data/v9.2/ExportSolution", tok,
                     {"SolutionName": SOL, "Managed": False})
    if s >= 400:
        raise SystemExit(f"ExportSolution -> {s}: {raw[:600]}")
    b64 = json.loads(raw)["ExportSolutionFile"]
    out = os.path.join(FILES, f"{SOL}.zip")
    open(out, "wb").write(base64.b64decode(b64))
    print("WROTE", out, os.path.getsize(out), "bytes")


def _import_new():
    tok = new_token()
    import uuid
    zip_path = os.path.join(FILES, f"{SOL}.zip")
    b64 = base64.b64encode(open(zip_path, "rb").read()).decode()
    job = str(uuid.uuid4())
    body = {"OverwriteUnmanagedCustomizations": True, "PublishWorkflows": False,
            "CustomizationFile": b64, "ImportJobId": job}
    print("importing", os.path.getsize(zip_path), "bytes into new env...")
    s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/ImportSolution", tok, body)
    print("ImportSolution:", s, (raw[:400] if s >= 400 else b"OK"))
    if s >= 400:
        raise SystemExit("import failed")
    # publish
    s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/PublishAllXml", tok, {})
    print("PublishAllXml:", s)


SITEMAP_XML = ('<SiteMap IntroducedVersion="7.0.0.0"><Area Id="area_kiosk" '
    'ResourceId="SitemapDesigner.NewTitle" ShowGroups="true" IntroducedVersion="7.0.0.0">'
    '<Titles><Title LCID="1033" Title="Check-In" /></Titles>'
    '<Group Id="group_kiosk" ResourceId="SitemapDesigner.NewGroup" IntroducedVersion="7.0.0.0" '
    'IsProfile="false"><Titles><Title LCID="1033" Title="Kiosk" /></Titles>'
    '<SubArea Id="subarea_queue" Entity="crcab_queue" Client="All" AvailableOffline="true" '
    'PassParams="false" Sku="All,OnPremise,Live,SPLA">'
    '<Titles><Title LCID="1033" Title="Flagstar Queue" /></Titles></SubArea>'
    '</Group></Area></SiteMap>')


def _build_app_new():
    tok = new_token()
    def g(p): return get(NEW_ORG, p, tok)
    # collect component ids
    md = g("/EntityDefinitions(LogicalName='crcab_queue')?$select=MetadataId")["MetadataId"]
    forms = [f["formid"] for f in g("/systemforms?$select=formid&$filter=objecttypecode eq 'crcab_queue' and type eq 2").get("value", [])]
    views = [v["savedqueryid"] for v in g("/savedqueries?$select=savedqueryid&$filter=returnedtypecode eq 'crcab_queue'").get("value", [])]
    print("entity", md, "forms", forms, "views", len(views))
    # appmodule (idempotent)
    UNAME = "crcab_FlagstarKioskCheckin"
    ex = g(f"/appmodules?$select=appmoduleid,appmoduleidunique&$filter=uniquename eq '{UNAME}'")
    if ex.get("value"):
        appid = ex["value"][0]["appmoduleid"]
        print("appmodule exists", appid)
    else:
        s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/appmodules", tok, {
            "name": "Flagstar Kiosk Check-in", "uniquename": UNAME,
            "formfactor": 1, "clienttype": 4, "navigationtype": 0,
            "description": "Flagstar branch kiosk check-in",
            "webresourceid": "15fea909-70eb-4423-b04e-000a74f98856"})
        appid = h.get("OData-EntityId", "").split("(")[-1].rstrip(")")
        print("created appmodule", s, appid)
    # sitemap (idempotent)
    exsm = g(f"/sitemaps?$select=sitemapid&$filter=sitemapnameunique eq '{UNAME}'")
    if exsm.get("value"):
        smid = exsm["value"][0]["sitemapid"]
        _req("PATCH", NEW_ORG + f"/api/data/v9.2/sitemaps({smid})", tok, {"sitemapxml": SITEMAP_XML})
        print("sitemap exists (patched)", smid)
    else:
        s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/sitemaps", tok, {
            "sitemapname": UNAME, "sitemapnameunique": UNAME, "sitemapxml": SITEMAP_XML})
        smid = h.get("OData-EntityId", "").split("(")[-1].rstrip(")")
        print("created sitemap", s, smid)
    # attach components via AddAppComponents action
    comps = [{"componenttype": 62, "objectid": smid},
             {"componenttype": 1, "objectid": md, "rootcomponentbehavior": 0}]
    for f in forms:
        comps.append({"componenttype": 60, "objectid": f})
    for v in views:
        comps.append({"componenttype": 26, "objectid": v})
    for c in comps:
        body = {"AppModuleUniqueName": UNAME, "ComponentType": c["componenttype"],
                "ComponentId": c["objectid"]}
        s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/AddAppComponents", tok, {
            "AppId": appid,
            "Components": [dict({"@odata.type": "Microsoft.Dynamics.CRM." + (
                "sitemap" if c["componenttype"] == 62 else
                "systemform" if c["componenttype"] == 60 else
                "savedquery" if c["componenttype"] == 26 else "entity")},
                **({"sitemapid": c["objectid"]} if c["componenttype"] == 62 else
                   {"formid": c["objectid"]} if c["componenttype"] == 60 else
                   {"savedqueryid": c["objectid"]} if c["componenttype"] == 26 else
                   {"MetadataId": c["objectid"]}))]})
        print("  addcomp", c["componenttype"], s, (raw[:120] if s >= 400 else b"ok"))
    # publish app + all
    s, h, raw = _req("POST", NEW_ORG + f"/api/data/v9.2/appmodules({appid})/Microsoft.Dynamics.CRM.PublishAppModule", tok, {})
    print("PublishAppModule", s, (raw[:200] if s >= 400 else b"ok"))
    s, h, raw = _req("POST", NEW_ORG + "/api/data/v9.2/PublishAllXml", tok, {})
    print("PublishAllXml", s)
    print("APP URL:", NEW_ORG + "/main.aspx?appid=" + appid)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "inspect"
    if cmd == "package":
        _export_old()
        sys.exit(0)
    if cmd == "import":
        _import_new()
        sys.exit(0)
    if cmd == "buildapp":
        _build_app_new()
        sys.exit(0)
    tok = old_token()
    APPID = "aedf8383-df29-f111-8342-002248357e0e"
    if cmd == "inspect":
        who = get(OLD_ORG, "/WhoAmI", tok)
        print("OLD WhoAmI OrgId:", who.get("OrganizationId"))
        am = get(OLD_ORG, f"/appmodules({APPID})?$select=name,uniquename,formfactor,appmoduleidunique", tok)
        print("APP:", am.get("name"), "| unique:", am.get("uniquename"))
        sc = get(OLD_ORG, f"/solutioncomponents?$select=componenttype&$expand=solutionid($select=uniquename,friendlyname,ismanaged)&$filter=objectid eq {APPID}", tok)
        print("SOLUTIONS CONTAINING APP:")
        for c in sc.get("value", []):
            sol = c.get("solutionid", {})
            print("  -", sol.get("uniquename"), "|", sol.get("friendlyname"), "| managed:", sol.get("ismanaged"))
        comps = get(OLD_ORG, f"/appmodulecomponents?$select=objectid,componenttype&$filter=_appmoduleidunique_value eq {am.get('appmoduleidunique')}", tok)
        from collections import Counter
        ct = Counter(c.get("componenttype") for c in comps.get("value", []))
        print("APP COMPONENT TYPE COUNTS:", dict(ct))
    elif cmd == "detail":
        am = get(OLD_ORG, f"/appmodules({APPID})?$select=name,appmoduleidunique", tok)
        comps = get(OLD_ORG, f"/appmodulecomponents?$select=objectid,componenttype&$filter=_appmoduleidunique_value eq {am.get('appmoduleidunique')}", tok)
        sitemap_id = next((c["objectid"] for c in comps.get("value", []) if c.get("componenttype") == 62), None)
        print("sitemapid:", sitemap_id)
        if sitemap_id:
            sm = get(OLD_ORG, f"/sitemaps({sitemap_id})?$select=sitemapxml", tok)
            xml = sm.get("sitemapxml", "")
            import re
            ents = sorted(set(re.findall(r'Entity="([^"]+)"', xml)))
            print("SITEMAP ENTITIES:", ents)
        # find check-in-ish tables
        md = get(OLD_ORG, "/EntityDefinitions?$select=LogicalName,SchemaName,DisplayName,PrimaryNameAttribute,LogicalCollectionName&$filter=IsCustomEntity eq true", tok)
        print("CUSTOM TABLES matching checkin/kiosk/queue:")
        for e in md.get("value", []):
            ln = e.get("LogicalName", "")
            if any(k in ln for k in ("checkin", "check_in", "kiosk", "queue", "lobby", "visit")):
                dn = (e.get("DisplayName", {}) or {}).get("UserLocalizedLabel", {})
                print("  -", ln, "| set:", e.get("LogicalCollectionName"), "| primary:", e.get("PrimaryNameAttribute"), "| disp:", dn.get("Label") if dn else None)

