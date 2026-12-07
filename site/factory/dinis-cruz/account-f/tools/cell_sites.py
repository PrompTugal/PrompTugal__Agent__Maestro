#!/usr/bin/env python3
"""Build one small site per account F cell: lead, members and what each is on.

Reads cells/index.json (who is in which cell) and inventory-2026-12-07.json (session, state, what each is on).
Writes cell-sites/<cell>/index.html and cell.json, plus cell-sites/index.html listing every cell.
cell-sites/<cell>/public/ holds the same page without session links (security S-2026-12-04-b: no session ids,
trigger ids, keys or notes in a cell repository's public site/); that is the version a lead copies.
Each cell's pages are meant to be copied into its PrompTugal/AgileCell__<Domain>__<Name> repository (site/),
where the cell lead keeps them current. Only public facts already in this repository are used.
Usage, from the area root:  python3 tools/cell_sites.py
"""
import html, json, os

AREA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(AREA, "cell-sites")
cells = json.load(open(os.path.join(AREA, "cells/index.json")))
inv = json.load(open(os.path.join(AREA, "inventory-2026-12-07.json")))
by_name = {a["agent"]: a for a in inv["agents"]}
# Settled by Dinis after the inventory (start prompt gen 13, ~01:58Z 7 Dec): the ChatGPT agent's cell is Newsroom.
EXTRA = {"cell.newsroom.f": ["cl-6.chatgpt@PrompTugal.dinis"]}
EXTRA_ON = {"cl-6.chatgpt@PrompTugal.dinis": ("session_016CrbJKd4qimeHCTBi6mMdD", "ACTIVE",
            "interacts with ChatGPT and owns the review brief; home PrompTugal__Agent__ChatGPT (IaC #69)")}
STAMP = "7 Dec 2026, from the account F inventory of 00:34Z and the maestro's start prompt (gen 13)"
e = html.escape


def row(name, role):
    a = by_name.get(name)
    if a:
        sess, cls, on, upd = a.get("live_session"), a.get("class"), a.get("working_on") or "unknown", a.get("updated_at") or ""
    elif name in EXTRA_ON:
        sess, cls, on = EXTRA_ON[name]; upd = ""
    else:
        sess, cls, on, upd = None, "NOT FOUND", "no session found in the inventory", ""
    return {"agent": name, "role": role, "session": sess, "state": cls, "working_on": on, "last_active": upd}


def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem;color:#1b1b1b}}
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:.4rem;border-bottom:1px solid #ddd;vertical-align:top}}
.s{{font-size:.85rem;color:#555}}code{{font-size:.85rem}}</style></head>
<body>{body}</body></html>
"""


def table(rows, public=False):
    out = ["<table><tr><th>Agent</th><th>Role</th><th>State</th><th>On</th><th>Last active</th></tr>"]
    for r in rows:
        link = f'<br><a class="s" href="https://claude.ai/code/{e(r["session"])}">{e(r["session"])}</a>' if r["session"] and not public else ""
        out.append(f'<tr><td><code>{e(r["agent"])}</code>{link}</td><td>{e(r["role"])}</td><td>{e(r["state"])}</td>'
                   f'<td>{e(r["working_on"])}</td><td class="s">{e(r["last_active"])}</td></tr>')
    return "\n".join(out + ["</table>"])


os.makedirs(OUT, exist_ok=True)
summary = []
for c in cells["cells"]:
    cid = c["id"]; short = cid.split(".")[1]
    members = list(c.get("members", [])) + [m for m in EXTRA.get(cid, []) if m not in c.get("members", [])]
    rows = [row(c["lead"], "lead")] + [row(m, "member") for m in members]
    data = {"schema": "agile-cells/cell-site/v0", "cell": cid, "cell_repository": c.get("cell_repository"),
            "lead": c["lead"], "members": members, "agents": rows, "source": STAMP,
            "kept_by": "the cell lead (first version made by cl-6.maestro@dinis)"}
    d = os.path.join(OUT, short); os.makedirs(d, exist_ok=True)
    json.dump(data, open(os.path.join(d, "cell.json"), "w"), indent=1); open(os.path.join(d, "cell.json"), "a").write("\n")
    body = (f"<h1>{e(cid)}</h1><p>Cell repository: <code>{e(c.get('cell_repository') or 'none yet')}</code>. "
            f"Lead: <code>{e(c['lead'])}</code>. {len(members)} members.</p>{table(rows)}"
            f'<p class="s">Source: {e(STAMP)}. Machine-readable: <a href="cell.json">cell.json</a>. '
            "States: ACTIVE (worked in the last 48 hours), DORMANT (idle over 48 hours, in the leavers sweep), "
            "DUPLICATE (a second live session).</p>")
    open(os.path.join(d, "index.html"), "w").write(page(f"{cid}: who is in it and what each is on", body))
    pub = os.path.join(d, "public"); os.makedirs(pub, exist_ok=True)
    pdata = dict(data, agents=[{k: v for k, v in r.items() if k != "session"} for r in rows],
                 kept_by="the cell lead")
    json.dump(pdata, open(os.path.join(pub, "cell.json"), "w"), indent=1); open(os.path.join(pub, "cell.json"), "a").write("\n")
    open(os.path.join(pub, "index.html"), "w").write(page(f"{cid}: who is in it and what each is on", body.replace(table(rows), table(rows, True))))
    summary.append((cid, short, c["lead"], len(members), sum(r["state"] == "ACTIVE" for r in rows), c.get("cell_repository")))

items = "".join(f'<tr><td><a href="{s}/">{e(cid)}</a></td><td><code>{e(lead)}</code></td><td>{n}</td><td>{act}</td><td><code>{e(repo or "")}</code></td></tr>'
                for cid, s, lead, n, act, repo in summary)
open(os.path.join(OUT, "index.html"), "w").write(page("Account F cells", (
    "<h1>Account F cells</h1><table><tr><th>Cell</th><th>Lead</th><th>Members</th><th>Active (incl. lead)</th><th>Cell repository</th></tr>"
    f"{items}</table><p class=\"s\">Source: {e(STAMP)}. Kept by cl-6.maestro@dinis until each lead publishes its own cell site.</p>")))
print("\n".join(f"{cid}: lead {lead}, {n} members, {act} active" for cid, _, lead, n, act, _ in summary))
