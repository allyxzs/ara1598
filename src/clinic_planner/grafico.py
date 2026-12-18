
ACCENT="#34d399";TITLE="ARA 1598 — Community Legal Clinic Planner"
def svg(metrics):
 mx=max([v for _,v in metrics]+[1]);rows=[]
 for i,(label,v) in enumerate(metrics):
  w=int(420*v/mx);y=70+i*52
  rows.append(f'<text x="30" y="{y+18}" fill="#e2e8f0" font-size="15">{label}</text><rect x="230" y="{y}" width="{w}" height="26" rx="13" fill="{ACCENT}"/><text x="{245+w}" y="{y+18}" fill="#fff" font-size="15">{v}</text>')
 h=110+len(metrics)*52
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="100%" height="100%" fill="#0b1120"/><text x="30" y="40" fill="#fff" font-size="22" font-family="sans-serif">{TITLE}</text>\n'+ "\n".join(rows)+"\n</svg>\n"
