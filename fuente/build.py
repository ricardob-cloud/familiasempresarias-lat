#!/usr/bin/env python3
"""Genera un sitio estático legible por buscadores e IA a partir de sitio.json.

Uso: python3 build.py sitio.json estilo.css salida/
- Cada página sale como salida/<ruta>/index.html con todo el texto en el HTML inicial
  (sin JavaScript), datos estructurados JSON-LD, canonical, fecha visible y FAQ a la vista.
- También genera robots.txt, sitemap.xml y, si sitio.json trae "llms_txt": true, llms.txt.
El contenido de cada sección viene en HTML sencillo (p, ul, ol, table, h3) ya redactado.
"""
import json, sys, os, html, shutil
from datetime import date

def esc(t):
    return html.escape(t or "", quote=True)

def url_abs(s, ruta):
    return s["dominio"].rstrip("/") + ruta

def prefijo(ruta):
    prof = len([p for p in ruta.strip("/").split("/") if p])
    return "../" * prof if prof else "./"

def jsonld_org(s):
    o = {"@type": s.get("tipo_org", "Organization"), "@id": s["dominio"].rstrip("/") + "/#org",
         "name": s["marca"], "url": s["dominio"], "description": s["descripcion_corta"]}
    if s.get("razon_social"): o["legalName"] = s["razon_social"]
    if s.get("logo"): o["logo"] = url_abs(s, "/" + s["logo"].lstrip("/"))
    c = s.get("contacto", {})
    if c.get("telefono"): o["telephone"] = c["telefono"]
    if c.get("correo"): o["email"] = c["correo"]
    if s.get("zona"): o["areaServed"] = s["zona"]
    if s.get("perfiles"): o["sameAs"] = s["perfiles"]
    if s.get("experto"): o["founder"] = {"@id": url_abs(s, s["experto"]["ruta"]) + "#persona"}
    return o

def jsonld_pagina(s, p):
    g = [jsonld_org(s)]
    u = url_abs(s, p["ruta"])
    g.append({"@type": "WebPage", "@id": u, "url": u, "name": p["titulo"],
              "description": p["descripcion"], "inLanguage": s.get("idioma", "es-MX"),
              "dateModified": p.get("actualizado", s["actualizado"]),
              "isPartOf": {"@type": "WebSite", "name": s["marca"], "url": s["dominio"]}})
    t = p.get("tipo")
    if t == "servicio":
        sv = {"@type": "Service", "name": p.get("nombre", p["h1"]), "description": p["respuesta"],
              "provider": {"@id": s["dominio"].rstrip("/") + "/#org"}, "url": u}
        if p.get("precio"):
            sv["offers"] = {"@type": "Offer", "price": str(p["precio"]),
                            "priceCurrency": p.get("moneda", "MXN")}
        g.append(sv)
    if t == "experto" and s.get("experto"):
        e = s["experto"]
        per = {"@type": "Person", "@id": u + "#persona", "name": e["nombre"], "url": u}
        if e.get("cargo"): per["jobTitle"] = e["cargo"]
        if e.get("perfiles"): per["sameAs"] = e["perfiles"]
        per["worksFor"] = {"@id": s["dominio"].rstrip("/") + "/#org"}
        g.append(per)
    if t == "articulo":
        g.append({"@type": "Article", "headline": p["h1"], "url": u,
                  "dateModified": p.get("actualizado", s["actualizado"]),
                  "author": {"@id": url_abs(s, s["experto"]["ruta"]) + "#persona"} if s.get("experto") else s["marca"]})
    if p.get("faqs"):
        g.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in p["faqs"]]})
    if p["ruta"] != "/":
        partes = [x for x in p["ruta"].strip("/").split("/") if x]
        items = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": s["dominio"]}]
        items.append({"@type": "ListItem", "position": 2, "name": p.get("nombre", p["h1"]), "item": u})
        g.append({"@type": "BreadcrumbList", "itemListElement": items})
    return {"@context": "https://schema.org", "@graph": g}

def fecha_txt(iso):
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
             "septiembre", "octubre", "noviembre", "diciembre"]
    a, m, d = iso.split("-")
    return f"{int(d)} de {meses[int(m) - 1]} de {a}"

def render(s, p):
    pre = prefijo(p["ruta"])
    act = p.get("actualizado", s["actualizado"])
    menu = "".join(f'<li><a href="{pre}{m["ruta"].lstrip("/")}">{esc(m["texto"])}</a></li>' for m in s["menu"])
    pie = "".join(f'<li><a href="{pre}{m["ruta"].lstrip("/")}">{esc(m["texto"])}</a></li>' for m in s["pie"])
    cta = s["accion"]
    cta_href = cta["ruta"] if cta["ruta"].startswith("http") else pre + cta["ruta"].lstrip("/")
    secciones = "".join(
        f'<section class="band"><div class="wrap"><h2>{esc(sec["titulo"])}</h2>{sec["html"]}</div></section>'
        for sec in p.get("secciones", []))
    faqs = ""
    if p.get("faqs"):
        faqs = '<section class="band faq"><div class="wrap"><h2>Preguntas frecuentes</h2>' + "".join(
            f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in p["faqs"]) + "</div></section>"
    logo = f'<img src="{pre}{s["logo"]}" alt="{esc(s["marca"])}" height="40">' if s.get("logo") else esc(s["marca"])
    c = s.get("contacto", {})
    contacto = " · ".join(x for x in [
        f'Tel. <a href="tel:{esc(c["telefono"].replace(" ", ""))}">{esc(c["telefono"])}</a>' if c.get("telefono") else "",
        f'WhatsApp <a href="https://wa.me/{esc(c["whatsapp"])}">{esc(c["whatsapp"])}</a>' if c.get("whatsapp") else "",
        f'<a href="mailto:{esc(c["correo"])}">{esc(c["correo"])}</a>' if c.get("correo") else "",
        esc(c.get("direccion", ""))] if x)
    og = f'<meta property="og:image" content="{url_abs(s, "/" + s["og_imagen"])}">' if s.get("og_imagen") else ""
    return f"""<!DOCTYPE html>
<html lang="{s.get('idioma', 'es-MX')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['titulo'])}</title>
<meta name="description" content="{esc(p['descripcion'])}">
<link rel="canonical" href="{url_abs(s, p['ruta'])}">
<meta property="og:title" content="{esc(p['titulo'])}">
<meta property="og:description" content="{esc(p['descripcion'])}">
<meta property="og:url" content="{url_abs(s, p['ruta'])}">
<meta property="og:locale" content="es_MX">
<meta property="og:type" content="website">
{og}
<link rel="stylesheet" href="{pre}style.css">
<script type="application/ld+json">{json.dumps(jsonld_pagina(s, p), ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="{pre}">{logo}</a>
<nav><ul>{menu}</ul></nav><a class="btn" href="{cta_href}">{esc(cta['texto'])}</a></div></header>
<main>
<section class="page-head"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="answer">{esc(p['respuesta'])}</p>
<p class="updated">Actualizado el <time datetime="{act}">{fecha_txt(act)}</time>.</p>
</div></section>
{secciones}
{faqs}
<section class="band cta"><div class="wrap"><p><a class="btn" href="{cta_href}">{esc(cta['texto'])}</a></p></div></section>
</main>
<footer><div class="wrap"><p><strong>{esc(s['marca'])}</strong>. {esc(s['descripcion_corta'])}</p>
<p class="contacto">{contacto}</p>
<ul>{pie}</ul></div></footer>
</body>
</html>
"""

def main():
    src, css, out = sys.argv[1], sys.argv[2], sys.argv[3]
    s = json.load(open(src, encoding="utf-8"))
    s.setdefault("actualizado", date.today().isoformat())
    os.makedirs(out, exist_ok=True)
    shutil.copy(css, os.path.join(out, "style.css"))
    for a in s.get("archivos", []):  # logos e imágenes, rutas relativas a sitio.json
        dst = os.path.join(out, a)
        os.makedirs(os.path.dirname(dst) or out, exist_ok=True)
        shutil.copy(os.path.join(os.path.dirname(src), a), dst)
    for p in s["paginas"]:
        d = os.path.join(out, p["ruta"].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(render(s, p))
    dom = s["dominio"].rstrip("/")
    bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot",
            "Claude-User", "PerplexityBot", "Perplexity-User"]
    entren = s.get("bots_entrenamiento", "permitir")  # decisión escrita del dueño
    r = ["# Bots de búsqueda: permitidos"] + [f"User-agent: {b}\nAllow: /\n" for b in bots]
    r.append("# Bots de entrenamiento: " + entren)
    for b in ["GPTBot", "ClaudeBot", "Google-Extended"]:
        r.append(f"User-agent: {b}\n{'Allow: /' if entren == 'permitir' else 'Disallow: /'}\n")
    r.append("User-agent: *\nAllow: /\n")
    r.append(f"Sitemap: {dom}/sitemap.xml\n")
    open(os.path.join(out, "robots.txt"), "w", encoding="utf-8").write("\n".join(r))
    urls = "".join(f"<url><loc>{dom}{p['ruta']}</loc><lastmod>{p.get('actualizado', s['actualizado'])}</lastmod></url>"
                   for p in s["paginas"])
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    if s.get("llms_txt"):
        l = [f"# {s['marca']}", "", f"> {s['descripcion_corta']}", "", s.get("descripcion_larga", ""), "", "## Páginas"]
        l += [f"- [{p.get('nombre', p['h1'])}]({dom}{p['ruta']}): {p['respuesta']}" for p in s["paginas"]]
        open(os.path.join(out, "llms.txt"), "w", encoding="utf-8").write("\n".join(l) + "\n")
    print(f"{len(s['paginas'])} páginas en {out}")

if __name__ == "__main__":
    main()
