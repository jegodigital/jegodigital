#!/usr/bin/env python3
"""Semrush On Page SEO fixes for jegodigital.com, 2026-12-27.

  python3 apply.py <site public folder>            check only, writes nothing
  python3 apply.py <site public folder> --write    apply (backup goes to a new folder outside the site)

Every edit replaces one exact piece of text. If a page changed since the live copy
of 2026-12-27 and an anchor is missing or repeated, NOTHING is written to any page.
Running it twice is safe: pages that already carry every edit are skipped.
"""
import argparse, datetime, json, pathlib, re, sys, zoneinfo

MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

def head(old_t, new_t, old_d, new_d):
    """Title and description, everywhere they repeat in <head> (title, og, twitter, JSON-LD)."""
    e = []
    if old_t != new_t: e.append((old_t, new_t, "*"))
    if old_d != new_d: e.append((old_d, new_d, "*"))
    return e

PAGES = {}

# ---------------------------------------------------------------- SEO en Cancún
PAGES["blog/agencia-seo-en-cancun"] = head(
    "Agencia SEO en Cancún: Google, Maps e IA | JegoDigital",
    "Agencia SEO en Cancún: posicionamiento web, Maps y GEO",
    "Agencia SEO en Cancún: posicionamiento web, Google Maps y visibilidad en ChatGPT. Cómo elegir, qué incluye y un checklist de 10 minutos.",
    "Agencia SEO en Cancún: servicios de posicionamiento SEO y orgánico en Google, Maps y ChatGPT. Qué incluye, cuánto cuesta y cómo elegir.",
) + [
 ("Agencia SEO en Cancún: cómo elegir y qué debe hacer por tu negocio",
  "Agencia SEO en Cancún: posicionamiento web en Google y ChatGPT, y cómo elegir", "*"),
 ("El <strong>SEO en Cancún</strong> se juzga por conversaciones y citas.",
  "El trabajo se juzga por conversaciones y citas.", 1),
 ("<h2>¿Qué hace una agencia SEO en Cancún?</h2>", "<h2>¿Qué hace una agencia de posicionamiento web en Cancún?</h2>", 1),
 ("<strong>¿Cuál es la mejor agencia SEO en Cancún?</strong> No hay una sola mejor para todos.",
  "<strong>¿Cuál es la mejor empresa de SEO en Cancún?</strong> No hay una sola mejor para todos.", 1),
 ("<h2>Servicios SEO en Cancún: qué debe incluir</h2>\n",
  "<h2>Servicios SEO en Cancún: qué debe incluir</h2>\n"
  "    <p>Puedes contratar una consultoría, donde un experto en SEO revisa y tu equipo ejecuta, o el servicio completo, donde la agencia también hace los cambios.</p>\n", 1),
 ("<h2>Posicionamiento web en Cancún: ¿es lo mismo que SEO?</h2>",
  "<h2>Posicionamiento SEO, web y orgánico: ¿es lo mismo?</h2>", 1),
 ("<p>Sí, en el uso diario. SEO y posicionamiento web suelen nombrar el mismo trabajo: aparecer mejor en buscadores.",
  "<p>Sí, en el uso diario. Posicionamiento SEO, posicionamiento web y posicionamiento orgánico suelen nombrar el mismo trabajo: aparecer mejor en buscadores.", 1),
 ("Los dos pueden convivir. Esta página habla del trabajo orgánico.</p>\n",
  "Los dos pueden convivir. Esta página se centra en el trabajo orgánico.</p>\n\n"
  "    <h2>SEO, Google Ads o redes sociales: qué contratar primero</h2>\n"
  "    <p>Depende de cuándo necesitas los contactos y de lo que ya tienes. Una agencia de marketing digital seria te dice también cuándo no te conviene empezar por SEO.</p>\n"
  "    <div class=\"table-wrap\">\n      <table>\n        <thead>\n"
  "          <tr><th>Canal</th><th>Para qué sirve</th><th>Cuándo empezar por aquí</th></tr>\n        </thead>\n        <tbody>\n"
  "          <tr><td>SEO y Google Maps</td><td>Que te encuentre quien ya busca lo que vendes</td><td>Puedes esperar unos meses y quieres depender menos de los anuncios</td></tr>\n"
  "          <tr><td>Google Ads</td><td>Aparecer pronto en búsquedas con intención de compra</td><td>Necesitas contactos pronto y tienes presupuesto de pauta</td></tr>\n"
  "          <tr><td>Redes sociales</td><td>Dar confianza a quien te revisa antes de escribirte</td><td>Tu perfil está vacío o lleva meses sin publicar</td></tr>\n"
  "          <tr><td>GEO</td><td>Que ChatGPT y Gemini entiendan y puedan citar tu negocio</td><td>Tu sitio y tu ficha de Google ya están en orden</td></tr>\n"
  "        </tbody>\n      </table>\n    </div>\n"
  "    <p>Si atiendes también Playa del Carmen, Tulum o el resto de la Riviera Maya, pide una página por zona. Una sola página que nombra todas las ciudades rara vez responde bien a alguna.</p>\n", 1),
 ("<h2>GEO y AEO en Cancún: aparecer en ChatGPT y en las respuestas de IA</h2>\n    <p>AEO y GEO son nombres",
  "<h2>Agencia GEO en Cancún: posicionamiento en ChatGPT, Gemini y Google con IA</h2>\n"
  "    <p>Una agencia GEO prepara tu sitio para que los asistentes de inteligencia artificial lo entiendan. AEO y GEO son nombres", 1),
 ("asistentes como ChatGPT o las respuestas con IA lo entiendan y puedan citarlo. Eso se trabaja como práctica:",
  "asistentes como ChatGPT, Gemini o Perplexity lo entiendan y puedan citarlo. Se trabaja así:", 1),
 ("<h2>SEO para inmobiliarias en Cancún</h2>\n    <p>Una inmobiliaria en Cancún necesita páginas por zona y por proyecto, contenido en español y en inglés si vende a extranjeros, una ficha de Google completa y seguimiento rápido de cada contacto. La meta no es solo tráfico, sino conversaciones y citas con compradores.</p>\n",
  "<h2>SEO para inmobiliarias en Cancún</h2>\n", 1),
 ("<h2>Cómo elegir entre las agencias de SEO en Cancún</h2>", "<h2>Cómo elegir entre las empresas de SEO en Cancún</h2>", 1),
 ("¿Pueden mostrar capturas con fecha? Desconfía", "¿Pueden mostrar casos de éxito con capturas y fecha? Desconfía", 1),
 ("<h2 id=\"checklist\">Cómo evaluar una agencia SEO en Cancún en 10 minutos</h2>",
  "<h2 id=\"checklist\">Cómo evaluar a tu agencia en 10 minutos</h2>", 1),
 ("Agenda 15 minutos para revisar tu SEO en Cancún</h2>", "Agenda 15 minutos para revisar tu posicionamiento en Google</h2>", 1),
]

# ------------------------------------------- Agencia de marketing inmobiliario
PAGES["blog/agencia-marketing-inmobiliario-mexico"] = head(
    "Agencia de marketing inmobiliario en México y Cancún 2026",
    "Agencia de marketing inmobiliario en México y Cancún 2026",
    "Agencia de marketing inmobiliario en México y Cancún: qué hace, cómo elegirla y qué resultados pedir. Caso real: 148 llamadas agendadas.",
    "Agencia de marketing digital para inmobiliarias en México y Cancún: qué hace, cuánto cobra y cómo elegirla. Caso real: 148 llamadas agendadas.",
) + [
 ("Agencia de marketing inmobiliario en México y Cancún: qué hace, cuánto cobra y cómo elegir en 2026",
  "Agencia de marketing digital inmobiliario en México y Cancún: qué hace, cuánto cobra y cómo elegir en 2026", "*"),
 ("Si una agencia no sabe cuánto te cuesta cada cita, no está midiendo lo que importa.</p>\n",
  "Si una agencia no sabe cuánto te cuesta cada cita, no está midiendo lo que importa.</p>\n\n"
  "    <h3>¿Una agencia de marketing para inmobiliarias también vende propiedades?</h3>\n"
  "    <p>No. Consigue los contactos y las citas; tu equipo vende. Las inmobiliarias tradicionales suelen necesitarla cuando ya tienen asesores y les faltan compradores.</p>\n"
  "    <h3>Qué son las experiencias digitales para inmobiliarias</h3>\n"
  "    <p>Es lo que el comprador ve antes de visitar: un recorrido en video, una página por desarrollo con precio y ubicación, y respuestas por WhatsApp. Antes de pagar video o fotos de alta calidad, pregunta qué paso sigue después de verlos. Si no llevan a una cita, solo decoran.</p>\n"
  "    <h3>Google Ads, Meta Ads o redes sociales</h3>\n"
  "    <p>Meta Ads enseña tu propiedad a quien todavía no la busca. Google Ads responde a quien ya escribió la zona y el tipo de propiedad. Las redes sociales dan confianza a quien te revisa antes de escribir. Una agencia especializada en el mercado inmobiliario te dice por cuál empezar y por qué.</p>\n", 1),
 ("explica zonas, tipos de comprador y cómo llegan los leads.</p>\n",
  "explica zonas, tipos de comprador y cómo llegan los leads.</p>\n"
  "    <h3 id=\"riviera-maya\">Marketing inmobiliario en Tulum, Playa del Carmen y la Riviera Maya</h3>\n"
  "    <p>Los proyectos inmobiliarios de la Riviera Maya comparten mucho con Cancún, pero cada plaza necesita su propia página y sus propios anuncios. Muchos compradores buscan por ciudad o por zona.</p>\n"
  "    <ul>\n"
  "      <li><strong>Marketing inmobiliario en Tulum:</strong> explica desde el primer mensaje la ubicación exacta, los servicios del terreno y la etapa de la obra. Son dudas comunes de quien compra a distancia.</li>\n"
  "      <li><strong>Marketing inmobiliario en Playa del Carmen:</strong> separa a quien busca vivir ahí de quien busca rentar la propiedad. Cada uno necesita otro anuncio y otra página. Para propiedades de alto precio, revisa la guía de <a href=\"/blog/marketing-inmobiliario-de-lujo-cancun\">lujo en Cancún y Playa del Carmen</a>.</li>\n"
  "    </ul>\n"
  "    <p>¿Buscas una agencia de marketing digital en Tulum o en Cancún para tu inmobiliaria? Trabajamos <a href=\"/paid-ads\">Meta Ads y Google Ads</a>, <a href=\"/social-media-management\">manejo de redes sociales como Instagram</a>, generación de leads y <a href=\"/ai-visibility\">visibilidad en buscadores con IA</a>.</p>\n", 1),
]

# ------------------------------------------------------ Publicidad inmobiliaria
PAGES["blog/publicidad-inmobiliaria-mexico-2026"] = head(
    "", "",
    "Publicidad inmobiliaria y publicidad de casas: 10 ideas con ejemplos reales, textos para copiar y qué canal usar primero.",
    "Publicidad inmobiliaria, de bienes raíces y de casas: 10 ideas de anuncios para inmobiliarias con ejemplos reales y textos para copiar.",
) + [
 ("<h1>Publicidad inmobiliaria: 10 ideas con ejemplos para vender casas en México</h1>",
  "<h1>Publicidad inmobiliaria: 10 ideas de anuncios para inmobiliarias y para vender casas en México</h1>", 1),
 ("Las ideas sirven como anuncios para vender casas y como publicidad para inmobiliarias y asesores de bienes raíces.",
  "Las ideas sirven como anuncios para vender casas y como publicidad de bienes raíces en general: departamentos, terrenos y preventas, para inmobiliarias y para asesores.", 1),
]

# ------------------------------------------------------ ChatGPT inmobiliarias
PAGES["blog/como-aparecer-en-chatgpt-inmobiliaria-2026"] = [
 ("<p class=\"lead\">ChatGPT para inmobiliarias sirve para dos cosas:", "<p class=\"lead\">ChatGPT sirve para dos cosas en una inmobiliaria:", 1),
 ("<h2>¿Para qué sirve ChatGPT en una inmobiliaria?</h2>", "<h2>¿Para qué le sirve ChatGPT a un agente inmobiliario?</h2>", 1),
 ("<p>Además de recomendarte, ChatGPT puede quitarle trabajo a tu equipo.", "<p>Además de recomendarte, los asistentes de IA pueden quitarle trabajo a tu equipo.", 1),
 ("Si buscas instrucciones para copiar, están en", "Si buscas más instrucciones para copiar, están en", 1),
 ("<h2>Qué necesita ChatGPT para recomendar una inmobiliaria</h2>\n",
  "<h3>Tres prompts de ChatGPT para empezar hoy</h3>\n"
  "    <p>La inteligencia artificial genera contenido genérico si le das datos genéricos. Copia estos textos y cambia lo que va entre corchetes:</p>\n"
  "    <ul>\n"
  "        <li><strong>Descripciones de propiedades:</strong> «Escribe la descripción de [tipo de propiedad] en [zona] con estos datos: [medidas, recámaras, precio]. No agregues nada que no esté en la lista. Máximo 120 palabras».</li>\n"
  "        <li><strong>Mensajes de seguimiento:</strong> «Un comprador preguntó por [propiedad] hace [días] y no respondió. Escribe un WhatsApp de dos líneas que le ofrezca [dato nuevo] y termine con una sola pregunta».</li>\n"
  "        <li><strong>Preguntas de clientes potenciales:</strong> «Estas son 10 conversaciones con compradores: [texto sin nombres ni teléfonos]. Dime las 5 dudas que más se repiten y redacta una respuesta corta para cada una».</li>\n"
  "    </ul>\n"
  "    <p>Lee el texto generado antes de enviarlo y no pegues datos personales de tus clientes. ChatGPT te ayuda a redactar borradores, pero no contesta solo a tus prospectos. Para eso existen los agentes de IA conectados a WhatsApp, como el <a href=\"/agente-whatsapp\">agente de WhatsApp para inmobiliarias</a>.</p>\n\n"
  "    <h2>Qué necesita la IA para recomendar una inmobiliaria</h2>\n", 1),
 ("<h2>Cómo escribir una página inmobiliaria para ChatGPT</h2>", "<h2>Cómo escribir una página que la IA pueda citar</h2>", 1),
]

# ------------------------------------------------------------------------- CRM
PAGES["crm-inmobiliario-mexico"] = [
 ("Es que no hay <strong class=\"text-white\">una sola\n                        fuente de verdad</strong>.",
  "Es que muchas empresas del sector inmobiliario no tienen <strong class=\"text-white\">una sola\n                        fuente de verdad</strong>.", 1),
 ("Tus leads llegan automáticamente. Sin copiar-pegar.",
  "Los leads de tus portales inmobiliarios, anuncios y formularios llegan automáticamente. Sin copiar-pegar.", 1),
]

# ------------------------------------------------------------------------ Blog
PAGES["blog"] = [
 (">Blog &amp; <span\n", ">Blog de <span\n", 1),
 (">Insights</span></h1>", ">marketing inmobiliario</span></h1>", 1),
 ("            Estrategias de <span style=\"color:#C5A059;font-weight:700\">Marketing Digital</span> e Inteligencia Artificial\n            para líderes inmobiliarios en México.\n",
  "            Guías para el sector inmobiliario en México: anuncios en Facebook e Instagram, Google, WhatsApp e inteligencia artificial.\n"
  "            ¿Buscas una agencia digital inmobiliaria? Empieza por\n"
  "            <a href=\"/blog/agencia-marketing-inmobiliario-mexico\" style=\"color:#C5A059;font-weight:700\">cómo elegir una agencia de marketing inmobiliario</a>.\n", 1),
]

# -------------------- Página que ya gana «marketing inmobiliario en cancún»
PAGES["blog/marketing-inmobiliario-de-lujo-cancun"] = [
 ("guía de agencias de marketing inmobiliario en México</a>.",
  "guía de agencias de marketing inmobiliario en México</a>. Si tu proyecto está en Cancún, conoce el servicio de <a href=\"/agencia-marketing-inmobiliario-cancun\">marketing inmobiliario en Cancún</a>.", 1),
]

NO_DATE = {"crm-inmobiliario-mexico", "blog", "blog/marketing-inmobiliario-de-lujo-cancun"}

def find(root, slug):
    for c in (root / f"{slug}.html", root / slug / "index.html"):
        if c.is_file(): return c

def patch(slug, s, day):
    errs, n = [], 0
    for old, new, count in PAGES[slug]:
        if old == new: continue
        if new in s and (old not in s or old in new): continue      # already applied
        c = s.count(old)
        if c == 0 or (count != "*" and c != count):
            errs.append(f"{slug}: expected {count}, found {c}: {old[:80]!r}"); continue
        s = s.replace(old, new); n += 1
    if n and not errs and slug not in NO_DATE:
        iso, txt = day.isoformat(), f"{day.day} de {MESES[day.month-1]} de {day.year}"
        s = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d\d-\d\d', r"\g<1>" + iso, s)
        s = re.sub(r'(article:modified_time"\s+content=")\d{4}-\d\d-\d\d', r"\g<1>" + iso, s)
        s = re.sub(r'(Actualizado: <time datetime=")[\d-]+(">)[^<]+', rf"\g<1>{iso}\g<2>{txt}", s)
        s = re.sub(r"(Actualizado el )\d+ de \w+ de \d{4}", rf"\g<1>{txt}", s)
    for m in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", s, re.S):
        json.loads(m)
    return s, n, errs

def main():
    p = argparse.ArgumentParser(); p.add_argument("root", type=pathlib.Path)
    p.add_argument("--write", action="store_true"); p.add_argument("--date")
    a = p.parse_args()
    day = datetime.date.fromisoformat(a.date) if a.date else datetime.datetime.now(zoneinfo.ZoneInfo("America/Cancun")).date()
    out, errs = [], []
    for slug in PAGES:
        f = find(a.root, slug)
        if not f: errs.append(f"{slug}: file not found"); continue
        s, n, e = patch(slug, f.read_bytes().decode("utf8"), day)
        errs += e; out.append((f, s, n)); print(f"{n:3} edits  {f}")
    sm = a.root / "sitemap.xml"
    if sm.is_file():
        x = sm.read_bytes().decode("utf8"); y = x
        for (f, s, n), slug in zip(out, PAGES):
            if n and slug not in NO_DATE:
                y = re.sub(rf"(<loc>https://jegodigital\.com/{re.escape(slug)}</loc>\s*<lastmod>)[\d-]+", rf"\g<1>{day.isoformat()}", y)
        out.append((sm, y, int(x != y)))
    else: print("WARNING: no sitemap.xml here, lastmod not updated")
    if errs: sys.exit("STOPPED, nothing written:\n  " + "\n  ".join(errs))
    if a.write and any(n for _, _, n in out):
        bak = pathlib.Path.home() / "semrush-backups" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        if a.root.resolve() in bak.resolve().parents: sys.exit("STOPPED: backup folder is inside the site")
        for f, s, n in out:
            if n:
                b = bak / f.relative_to(a.root); b.parent.mkdir(parents=True, exist_ok=True)
                b.write_bytes(f.read_bytes())
                f.write_bytes(s.encode("utf8"))
        print("written; originals saved in", bak)
    else: print("nothing written")

if __name__ == "__main__": main()
