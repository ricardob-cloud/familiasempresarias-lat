#!/usr/bin/env python3
"""Genera sitio/sitio.json de familiasempresarias.lat v1.0 desde la Base de conocimiento v1.3."""
import json

P = "[PENDIENTE: {}]"
def pend(t):
    return f'<span class="pendiente">[PENDIENTE: {t}]</span>'

CIFRA = ('<p>De acuerdo con el estudio del CIFEM, BBVA e IPADE (7.ª edición, octubre de 2026), '
         'solo el <strong>23%</strong> de las empresas familiares mexicanas está en segunda generación '
         'y apenas el <strong>9%</strong> llega a la tercera. El mismo estudio ubica al <strong>46%</strong> '
         'en riesgo de desaparecer.</p>')

TRAYECTORIA = ('<ul><li><strong>190</strong> sucesiones generacionales acompañadas.</li>'
               '<li><strong>127</strong> consejos de familia acompañados.</li>'
               '<li>Más de <strong>90</strong> protocolos familiares.</li>'
               '<li>Consultoría a más de <strong>250</strong> empresas familiares.</li>'
               '<li>Más de <strong>1,300</strong> integrantes de familias empresarias capacitados.</li>'
               '<li>Consejero en <strong>42</strong> consejos familiares de primera, segunda y tercera generación.</li></ul>')

DIAG_CTA = '<p><a class="btn" href="/diagnostico/">Haz tu diagnóstico de continuidad (gratis, de 5 a 8 minutos)</a></p>'

def servicio(tension, enfoque, incluye, no_incluye, proceso, precio, si, no):
    return [
        {"titulo": "¿Cuál es la tensión?", "html": f"<p><strong>La tensión:</strong> {tension}</p><p><strong>Nuestro enfoque:</strong> {enfoque}</p>"},
        {"titulo": "¿Qué incluye y qué no?", "html": "<h3>Incluye</h3><ul>" + "".join(f"<li>{x}</li>" for x in incluye) + "</ul><h3>No incluye</h3><ul>" + "".join(f"<li>{x}</li>" for x in no_incluye) + "</ul>"},
        {"titulo": "¿Cómo lo hacemos y cuánto tarda?", "html": proceso},
        {"titulo": "¿Cuánto cuesta?", "html": precio},
        {"titulo": "¿Para quién es y para quién no?", "html": f"<h3>Es para ti si</h3><p>{si}</p><h3>No es para ti si</h3><p>{no}</p>"},
        {"titulo": "¿Quién lo hace?", "html": "<p>Ricardo Bolaños, consejero de empresas y director de ABCon.</p>" + TRAYECTORIA + '<p><a href="/ricardo-bolanos/">Conoce su trayectoria</a></p>'},
    ]

PRECIO_PEND = "<p>Cada proyecto se cotiza según el tamaño de la familia, el número de socios y empresas, y la etapa en que están. " + pend("rango de precio y duración") + ' Los precios se dan en pesos mexicanos, más IVA, con CFDI. <a href="/precios/">Ver precios</a>.</p>'

# ---------- Diagnóstico ----------
DIMS = [
    ("dep", "Dependencia del dueño", "¿Cuántas decisiones importantes de la empresa pasan por ti?",
     ["Casi todas: si no estoy, todo se detiene", "Muchas, aunque el equipo resuelve lo diario", "Pocas: hay responsables con autoridad para decidir"]),
    ("din", "Dinero de la familia y de la empresa", "¿Está separado el dinero de la familia del de la empresa?",
     ["No, se mezcla con frecuencia", "En parte, hay reglas pero no siempre se cumplen", "Sí, con reglas claras y por escrito"]),
    ("suc", "Claridad de sucesión", "¿Está claro quién va a dirigir la empresa, cuándo y cómo?",
     ["No se ha hablado", "Se ha hablado, pero no hay nada decidido ni escrito", "Sí, hay un plan escrito con fechas"]),
    ("pro", "Reglas de la familia", "¿Tiene la familia reglas escritas sobre quién entra a la empresa, sueldos y dividendos?",
     ["No", "Hay acuerdos de palabra", "Sí, un protocolo familiar firmado o en revisión"]),
    ("gob", "Órganos de gobierno", "¿Tienen consejo de familia o consejo de administración que sesione con regularidad?",
     ["No", "Existe en el papel, pero casi no sesiona", "Sí, sesiona con calendario, orden del día y acuerdos"]),
    ("con", "Comunicación y conflictos", "¿Cómo se resuelven los desacuerdos entre familiares sobre la empresa?",
     ["Se evitan o terminan en pleito", "Se platican, pero se quedan sin resolver", "Hay un espacio y un mecanismo para resolverlos"]),
    ("gen", "Siguiente generación", "¿Se está preparando a la siguiente generación para dirigir o para ser buenos socios?",
     ["No", "De manera informal", "Sí, con un plan de desarrollo"]),
    ("pat", "Blindaje patrimonial y legal", "¿Están en orden el testamento, los estatutos y los acuerdos entre accionistas?",
     ["No, o no lo sé", "Algunos documentos, sin revisar en conjunto", "Sí, revisados y coordinados entre sí"]),
]
form = ['<form id="diagnostico" class="diag" onsubmit="return feDiag(event)">',
        '<p>Contesta las 8 preguntas. Al final ves tu resultado en pantalla y puedes enviárnoslo para recibir tus recomendaciones.</p>']
for i, (k, dim, q, ops) in enumerate(DIMS, 1):
    form.append(f'<fieldset><legend>{i}. {dim}</legend><p>{q}</p>')
    for v, o in enumerate(ops):
        form.append(f'<label><input type="radio" name="{k}" value="{v}" required> {o}</label>')
    form.append('</fieldset>')
form.append('<fieldset><legend>Tus datos</legend>'
            '<label>Nombre <input name="nombre" required autocomplete="name"></label>'
            '<label>Correo <input name="correo" type="email" required autocomplete="email"></label>'
            '<label>WhatsApp <input name="whatsapp" type="tel" required autocomplete="tel"></label>'
            '<label>Empresa <input name="empresa" required></label>'
            '<label>Generación al frente <select name="generacion" required><option value="">Elige</option><option>Primera</option><option>Segunda</option><option>Tercera o más</option></select></label>'
            '<label>Número de colaboradores <select name="empleados" required><option value="">Elige</option><option>Menos de 10</option><option>10 a 50</option><option>51 a 250</option><option>Más de 250</option></select></label>'
            '<label>Estado o país <input name="estado" required></label>'
            '<label class="check"><input type="checkbox" name="aviso" required> Leí el <a href="/aviso-de-privacidad/">aviso de privacidad</a> y acepto que ABCon use estos datos para enviarme mi resultado y contactarme.</label>'
            '</fieldset>'
            '<p><button class="btn" type="submit">Ver mi resultado</button></p></form>'
            '<div id="resultado" class="resultado" hidden></div>')
dims_js = json.dumps([[k, d] for k, d, _, _ in DIMS], ensure_ascii=False)
form.append("""<script>
function feDiag(e){e.preventDefault();var f=e.target,d=%s,t=0,l=[],txt=[];
d.forEach(function(x){var v=+f.elements[x[0]].value;t+=v;var s=v==0?'En riesgo':v==1?'Con pendientes':'En buen camino';l.push('<li><strong>'+x[1]+':</strong> '+s+'</li>');txt.push(x[1]+': '+s);});
var g=t<=6?'En riesgo':t<=11?'Con pendientes':'En buen camino';
var m='Diagnóstico de Continuidad\\nNombre: '+f.nombre.value+'\\nEmpresa: '+f.empresa.value+'\\nCorreo: '+f.correo.value+'\\nWhatsApp: '+f.whatsapp.value+'\\nGeneración: '+f.generacion.value+'\\nColaboradores: '+f.empleados.value+'\\nEstado: '+f.estado.value+'\\nResultado general: '+g+' ('+t+' de 16)\\n'+txt.join('\\n');
var r=document.getElementById('resultado');
r.innerHTML='<h3>Tu resultado: '+g+' ('+t+' de 16 puntos)</h3><ul>'+l.join('')+'</ul><p>Envíanos tu resultado para recibir tus tres recomendaciones y agendar una llamada:</p><p><a class="btn" href="https://wa.me/525626542202?text='+encodeURIComponent(m)+'">Enviar por WhatsApp</a> <a class="btn btn2" href="mailto:ricardob@familiasempresarias.mx?subject='+encodeURIComponent('Diagnóstico de Continuidad · '+f.empresa.value)+'&body='+encodeURIComponent(m)+'">Enviar por correo</a></p>';
r.hidden=false;r.scrollIntoView();return false;}
</script>""" % dims_js)
DIAG_HTML = "".join(form)

# ---------- Páginas ----------
paginas = []

paginas.append({
 "ruta": "/", "tipo": "inicio", "nombre": "Inicio",
 "titulo": "Plan de sucesión para empresas familiares | ABCon",
 "descripcion": "ABCon ayuda a familias empresarias en México, América Latina y España a planear la sucesión, escribir su protocolo e instalar su consejo.",
 "h1": "¿Cómo hago para que mi empresa familiar no dependa de mí y mi familia siga unida?",
 "respuesta": "Con un plan de sucesión que decida a tiempo quién va a dirigir, cómo se transmite la propiedad y qué reglas sigue la familia. ABCon acompaña a familias empresarias en México, América Latina y España a planear la sucesión, escribir su protocolo familiar e instalar su consejo, para que la empresa no dependa del fundador y la familia siga unida.",
 "secciones": [
  {"titulo": "¿Te suena?", "html": "<ul>"
    '<li>"Todo pasa por mí. Si me voy de vacaciones, la empresa se detiene." <a href="/servicios/dejar-de-ser-cuello-de-botella/">Dejar de ser cuello de botella</a></li>'
    '<li>"No sé si mis hijos quieren seguir… o si están preparados." <a href="/plan-de-sucesion/">Plan de sucesión</a></li>'
    '<li>"Mis hijos son socios y ya no se hablan." <a href="/servicios/conflictos-familiares/">Conflictos familiares</a></li>'
    '<li>"Tengo testamento, pero no sé quién va a mandar." <a href="/guias/testamento-o-plan-de-sucesion/">Testamento o plan de sucesión</a></li>'
    '<li>"Ya contraté cursos y consultores, y todo volvió a lo mismo." <a href="/metodo/">Cómo trabajamos</a></li>'
    '<li>"¿Y los yernos y las nueras? ¿Pueden trabajar aquí?" <a href="/servicios/protocolo-familiar/">Protocolo familiar</a></li></ul>'},
  {"titulo": "¿Por qué tan pocas empresas familiares llegan a la tercera generación?", "html": CIFRA + "<p>Casi nunca es por falta de mercado. Es porque nadie decidió a tiempo quién manda, quién es dueño y cómo se toman las decisiones cuando el fundador ya no está en la mesa.</p>"},
  {"titulo": "¿Qué hace ABCon por tu familia?", "html":
    '<h3><a href="/plan-de-sucesion/">Plan de sucesión</a></h3><p>Cómo pasar el mando sin perder lo que construiste. Separamos las cuatro herencias: propiedad, mando, patrimonio y autoridad.</p>'
    '<h3><a href="/servicios/protocolo-familiar/">Protocolo familiar</a></h3><p>Reglas escritas antes del conflicto, redactadas con toda la familia.</p>'
    '<h3><a href="/servicios/consejo-de-familia/">Consejo de familia</a></h3><p>Un espacio formal para hablar de la empresa sin arruinar la comida del domingo.</p>'
    '<h3><a href="/servicios/blindaje-patrimonial/">Blindaje patrimonial y fiscal</a></h3><p>Proteger el patrimonio con criterio fiscal y legal mexicano.</p>'
    '<h3><a href="/servicios/dejar-de-ser-cuello-de-botella/">Dejar de ser cuello de botella</a></h3><p>Que la empresa funcione sin ti en la operación.</p>'
    '<h3><a href="/servicios/conflictos-familiares/">Conflictos familiares</a></h3><p>Qué hacer cuando los socios de la familia ya no se ponen de acuerdo.</p>'
    '<h3><a href="/servicios/consejero-externo/">Consejero externo y consejo con IA</a></h3><p>Minutas, acuerdos y tablero de seguimiento en cada sesión.</p>'
    '<h3><a href="/diplomado/">Diplomado en Dirección de Familias Empresarias</a></h3><p>120 horas en línea para salir con tu protocolo, no con apuntes.</p>'},
  {"titulo": "¿Cómo trabajamos?", "html": "<ol><li>Diagnóstico de la familia y la empresa.</li><li>Ordenar la empresa para que no dependa del dueño.</li><li>Reglas de la familia: protocolo y consejo de familia.</li><li>Sucesión y patrimonio.</li><li>Gobierno y acompañamiento, con consejo instalado y minutas con IA.</li></ol><p>Cada proyecto termina en algo que la familia usa: un plan de sucesión, un protocolo familiar listo para revisión legal o un consejo en funcionamiento. <a href=\"/metodo/\">Ver el método</a>.</p>"},
  {"titulo": "¿Para quién es y para quién no?", "html": "<p><strong>Es para</strong> empresas familiares de 10 a 250 colaboradores, en primera o segunda generación, en México, América Latina y España: fundadores que quieren soltar, sucesores que quieren entrar con reglas claras y hermanos socios que necesitan ponerse de acuerdo.</p><p><strong>No es para</strong> familias en un conflicto abierto que primero necesitan mediación; en ese caso te lo decimos y te orientamos.</p>"},
  {"titulo": "¿Quién está detrás?", "html": "<p>Ricardo Bolaños, consejero de empresas, consultor desde 1997 y consejero profesional desde 2002, dirige ABCon · AB Consultoría de Negocios.</p>" + TRAYECTORIA + '<p><a href="/ricardo-bolanos/">Conoce a Ricardo</a></p>'},
  {"titulo": "¿Por dónde empiezo?", "html": "<p>La mejor conversación familiar es la que se tiene a tiempo. Empieza con el diagnóstico de continuidad: 8 preguntas y ves tu resultado en pantalla.</p>" + DIAG_CTA},
 ],
 "faqs": [
  ["¿Cuándo debo empezar a planear la sucesión?", "Lo antes posible y siempre antes de que haya una urgencia. Una sucesión bien hecha toma años, no meses: hay que decidir quién dirige, preparar al sucesor y ordenar la propiedad mientras el fundador todavía puede acompañar la transición."],
  ["¿Sirve esto para una empresa pequeña?", "Sí. Trabajamos con empresas familiares desde 10 colaboradores. En una empresa pequeña la sucesión pesa más, porque casi todo depende del dueño; el plan se ajusta al tamaño y no requiere estructuras de empresa grande."],
  ["¿Trabajan en línea con familias fuera de la Ciudad de México?", "Sí. Trabajamos en línea con familias de todo México, América Latina y España, y en persona cuando el proyecto lo necesita."],
 ],
})

paginas.append({
 "ruta": "/plan-de-sucesion/", "tipo": "servicio", "nombre": "Plan de sucesión",
 "titulo": "Plan de sucesión para empresa familiar en México | ABCon",
 "descripcion": "Cómo planear la sucesión de una empresa familiar en México: las cuatro herencias, el proceso, qué incluye y cuánto cuesta. Con ABCon.",
 "h1": "¿Cómo se planea la sucesión de una empresa familiar en México?",
 "respuesta": "Se planea decidiendo, por separado y a tiempo, cuatro cosas que se heredan: la propiedad, el mando, el patrimonio y la autoridad. ABCon acompaña a la familia a decidir cada una, con su plan y su tiempo, hasta dejar un plan de sucesión escrito que la familia usa.",
 "secciones": servicio(
   "Cómo pasar el mando sin perder lo que construiste.",
   "Separamos las cuatro herencias: propiedad, mando, patrimonio y autoridad. Cada una tiene su plan y su tiempo.",
   ["Diagnóstico de la familia y la empresa.", "Plan para la propiedad: quién será dueño de las acciones y cómo se transmiten.", "Plan para el mando: quién dirigirá la operación y cómo se prepara.", "Plan para el patrimonio: cómo se protege y se ordena, con criterio fiscal y legal mexicano.", "Plan para la autoridad: quién decide qué y en qué órgano (consejo de familia, consejo de administración).", "Calendario de transición con responsables."],
   ["La redacción y firma de testamentos, estatutos o fideicomisos ante notario: los coordinamos con tus abogados y notarios.", "La revisión legal final de los documentos."],
   "<ol><li><strong>Diagnóstico</strong> de la familia y la empresa.</li><li><strong>Ordenar la empresa</strong> para que no dependa del dueño.</li><li><strong>Reglas de la familia</strong>: protocolo y consejo de familia.</li><li><strong>Sucesión y patrimonio</strong>: el plan de las cuatro herencias.</li><li><strong>Gobierno y acompañamiento</strong> de la transición.</li></ol><p>" + pend("duración de cada etapa") + "</p>",
   PRECIO_PEND,
   "eres fundador y quieres soltar sin que la empresa se caiga; eres sucesor y quieres entrar con reglas claras; o la familia ya sabe que el tema no puede esperar.",
   "la familia está en un conflicto abierto que primero necesita mediación, o buscas solo un trámite de herencia después de un fallecimiento (eso lo lleva un abogado sucesorio).") + [
  {"titulo": "¿Por qué tan pocas empresas familiares llegan a la siguiente generación?", "html": CIFRA},
  {"titulo": "¿Es lo mismo un testamento que un plan de sucesión?", "html": '<p>No. El testamento dice a quién le toca qué; el plan de sucesión dice quién va a mandar, cómo se van a tomar las decisiones y cómo sigue funcionando la empresa. El testamento es una pieza del plan, pero no lo sustituye. <a href="/guias/testamento-o-plan-de-sucesion/">Lee la comparación completa</a>.</p>'},
  {"titulo": "¿Y si ninguno de mis hijos quiere o puede dirigir?", "html": '<p>Entonces se separa la propiedad de la dirección: la familia puede seguir siendo dueña y contratar una dirección profesional, o decidir otra salida. <a href="/guias/mis-hijos-no-quieren-la-empresa/">Ver las opciones</a>.</p>'},
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA},
 ],
 "faqs": [
  ["¿Cuándo debo empezar a planear la sucesión?", "Antes de que haya una urgencia. Mientras el fundador está activo se puede preparar al sucesor, hacer la transición por etapas y ordenar la propiedad sin prisas ni pleitos."],
  ["¿Cuánto tarda un plan de sucesión?", "Depende del tamaño de la familia y de la empresa. " + P.format("rango de duración") + " La transición completa puede tomar varios años, porque incluye preparar al sucesor."],
  ["¿Cuánto cuesta un plan de sucesión?", "Se cotiza según el número de socios, empresas y la etapa en que está la familia. " + P.format("rango de precio en MXN") + " Los precios son en pesos mexicanos, más IVA, con CFDI."],
  ["¿Quién debe participar?", "El fundador, la siguiente generación y, según el caso, los cónyuges. Los abogados, notarios y contadores de la familia se suman para formalizar los documentos."],
  ["¿Trabajan en línea?", "Sí, con familias de todo México, América Latina y España."],
 ],
})

paginas.append({
 "ruta": "/diagnostico/", "tipo": "gancho", "nombre": "Diagnóstico de Continuidad",
 "titulo": "Diagnóstico de continuidad gratis | ABCon",
 "descripcion": "Diagnóstico gratuito de 8 preguntas para saber qué tan preparada está tu empresa familiar para la siguiente generación. De 5 a 8 minutos.",
 "h1": "¿Qué tan preparada está mi empresa familiar para la siguiente generación?",
 "respuesta": "Contesta 8 preguntas, una por cada tema que define la continuidad de una empresa familiar, y ve tu resultado en pantalla: en riesgo, con pendientes o en buen camino. Es gratis y toma de 5 a 8 minutos.",
 "secciones": [
  {"titulo": "¿Qué mide?", "html": "<ol>" + "".join(f"<li>{d}</li>" for _, d, _, _ in DIMS) + "</ol>"},
  {"titulo": "Haz tu diagnóstico", "html": DIAG_HTML},
  {"titulo": "¿Qué pasa después?", "html": "<p>Ves tu resultado al instante. Si nos lo envías, Ricardo Bolaños lo revisa y te contacta con tres recomendaciones para tu familia y la opción de agendar una llamada. " + pend("envío automático del reporte en PDF por correo y registro en el CRM") + "</p>"},
 ],
 "faqs": [
  ["¿Cuánto cuesta el diagnóstico?", "Nada. Es gratuito."],
  ["¿Cuánto tarda?", "De 5 a 8 minutos: son 8 preguntas de opción múltiple."],
  ["¿Qué hacen con mis datos?", "Los usamos solo para enviarte tu resultado y contactarte, según el aviso de privacidad."],
 ],
})

paginas.append({
 "ruta": "/precios/", "tipo": "precios", "nombre": "Precios",
 "titulo": "Cuánto cuesta un plan de sucesión | ABCon",
 "descripcion": "De qué depende el precio de un plan de sucesión o un protocolo familiar con ABCon, y el precio del diplomado: $27,500 MXN más IVA.",
 "h1": "¿Cuánto cuesta un plan de sucesión o un protocolo familiar?",
 "respuesta": "El precio de un plan de sucesión o de un protocolo familiar depende del número de socios y familiares que participan, de cuántas empresas hay y de la etapa en que está la familia. El diplomado abierto cuesta $27,500 MXN por participante, más IVA.",
 "secciones": [
  {"titulo": "¿De qué depende el precio?", "html": "<ul><li>Cuántos familiares y socios participan.</li><li>Cuántas empresas y razones sociales hay.</li><li>Si hay varias generaciones o ramas de la familia.</li><li>Si hay conflictos que atender antes de decidir.</li><li>Si el proyecto incluye ordenar el patrimonio y coordinar abogados, notarios y contadores.</li></ul>"},
  {"titulo": "¿Cuánto cuesta cada servicio?", "html": "<table><thead><tr><th>Servicio</th><th>Precio</th></tr></thead><tbody>"
    "<tr><td>Diagnóstico de Continuidad</td><td>Gratis</td></tr>"
    f"<tr><td>Plan de sucesión</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Protocolo familiar</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Consejo de familia</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Blindaje patrimonial y fiscal</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Dejar de ser cuello de botella</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Conflictos familiares</td><td>{pend('rango')}</td></tr>"
    f"<tr><td>Consejero externo y consejo con IA</td><td>Iguala mensual {pend('monto')}</td></tr>"
    "<tr><td>Diplomado en Dirección de Familias Empresarias (abierto)</td><td>$27,500 MXN por participante, más IVA</td></tr>"
    "</tbody></table>"},
  {"titulo": "¿Qué reglas aplican?", "html": "<p>Precios en pesos mexicanos, más IVA. Se emite CFDI. " + pend("empresa que factura y forma de pago") + "</p>"},
 ],
 "faqs": [
  ["¿Por qué no hay un precio único?", "Porque no cuesta lo mismo acompañar a un fundador con dos hijos que a tres ramas de una familia con varias empresas. Por eso explicamos de qué depende y cotizamos por escrito, por etapas."],
  ["¿Los precios incluyen IVA?", "No. Todos los precios son en pesos mexicanos más IVA, con CFDI."],
  ["¿Cómo obtengo una cotización?", "Haz el diagnóstico de continuidad o escríbenos por WhatsApp al 56 2654 2202."],
 ],
})

paginas.append({
 "ruta": "/servicios/", "tipo": "metodo", "nombre": "Servicios",
 "titulo": "Servicios para familias empresarias | ABCon",
 "descripcion": "Plan de sucesión, protocolo familiar, consejo de familia, blindaje patrimonial, conflictos y consejero externo para empresas familiares.",
 "h1": "¿Qué servicios ofrece ABCon a las familias empresarias?",
 "respuesta": "ABCon ofrece plan de sucesión, protocolo familiar, consejo de familia, blindaje patrimonial y fiscal, ayuda para que el dueño deje de ser cuello de botella, manejo de conflictos y consejero externo con consejo apoyado en IA. El plan de sucesión es el centro; los demás servicios lo acompañan.",
 "secciones": [
  {"titulo": "¿Qué servicio necesito?", "html": "<table><thead><tr><th>Si te pasa esto</th><th>Servicio</th></tr></thead><tbody>"
   '<tr><td>No está claro quién va a dirigir ni cómo se pasa la propiedad</td><td><a href="/plan-de-sucesion/">Plan de sucesión</a></td></tr>'
   '<tr><td>La familia no tiene reglas escritas</td><td><a href="/servicios/protocolo-familiar/">Protocolo familiar</a></td></tr>'
   '<tr><td>No hay un espacio para hablar de la empresa en familia</td><td><a href="/servicios/consejo-de-familia/">Consejo de familia</a></td></tr>'
   '<tr><td>Quieres proteger el patrimonio y pasar las acciones bien</td><td><a href="/servicios/blindaje-patrimonial/">Blindaje patrimonial y fiscal</a></td></tr>'
   '<tr><td>Todo pasa por ti</td><td><a href="/servicios/dejar-de-ser-cuello-de-botella/">Dejar de ser cuello de botella</a></td></tr>'
   '<tr><td>Los socios de la familia ya no se ponen de acuerdo</td><td><a href="/servicios/conflictos-familiares/">Conflictos familiares</a></td></tr>'
   '<tr><td>Quieres visión externa y seguimiento de acuerdos</td><td><a href="/servicios/consejero-externo/">Consejero externo y consejo con IA</a></td></tr>'
   '<tr><td>Quieres formarte con tu familia</td><td><a href="/diplomado/">Diplomado</a></td></tr>'
   "</tbody></table>"},
 ],
})

paginas.append({
 "ruta": "/servicios/protocolo-familiar/", "tipo": "servicio", "nombre": "Protocolo familiar",
 "titulo": "Protocolo familiar para empresa familiar | ABCon",
 "descripcion": "Qué es un protocolo familiar, qué incluye, cuánto tarda y cuánto cuesta. ABCon lo redacta con toda la familia hasta un borrador listo para firma.",
 "h1": "¿Qué es un protocolo familiar y cuánto cuesta y tarda hacerlo?",
 "respuesta": "Un protocolo familiar es el acuerdo escrito en el que la familia fija sus reglas sobre la empresa: quién puede trabajar en ella, cómo se eligen los puestos, cómo se reparten dividendos y cómo se resuelven los desacuerdos. ABCon lo redacta con toda la familia, sesión por sesión, hasta un borrador listo para revisión legal y firma.",
 "secciones": servicio(
   "Cómo poner reglas antes del conflicto sin que parezca desconfianza.",
   "Lo redactamos con toda la familia, sesión por sesión, hasta un borrador listo para revisión legal y firma.",
   ["Sesiones con la familia para acordar valores y reglas.", "Reglas de entrada, sueldos y salida de familiares, incluidos yernos y nueras.", "Reglas de propiedad, dividendos y venta de acciones.", "Órganos de gobierno: consejo de familia y su relación con el consejo de la empresa.", "Mecanismos para resolver desacuerdos.", "Borrador final listo para revisión legal y firma."],
   ["La revisión legal y la firma del protocolo, que hacen tus abogados y, si aplica, el notario."],
   "<p>Sesión por sesión con toda la familia. " + pend("número de sesiones y duración") + "</p>",
   PRECIO_PEND,
   "la familia quiere poner reglas antes de que haya un problema, o ya hay roces por quién entra a la empresa o cómo se reparten las utilidades.",
   "la familia no está dispuesta a sentarse a acordar, o busca solo un formato para llenar.") + [
  {"titulo": "¿Los yernos y las nueras pueden trabajar en la empresa?", "html": "<p>Pueden, si la familia lo decide y lo deja escrito. El protocolo define si pueden entrar, a qué puestos, con qué requisitos y qué papel tienen en las decisiones de la familia.</p>"},
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA},
 ],
 "faqs": [
  ["¿El protocolo familiar tiene validez legal?", "El protocolo es un acuerdo de la familia. Para que algunas reglas sean exigibles se trasladan a estatutos, acuerdos de accionistas o testamentos, que revisan y formalizan tus abogados y el notario."],
  ["¿Cuánto cuesta y cuánto tarda un protocolo familiar?", "Depende del tamaño de la familia y de si hay conflictos. " + P.format("rango de precio y duración") + " Precios en pesos, más IVA, con CFDI."],
  ["¿Quién participa?", "Los miembros de la familia que son o serán dueños, y los que trabajan en la empresa. La familia decide si participan los cónyuges."],
  ["¿Y si después cambian las cosas?", "El protocolo se revisa periódicamente en el consejo de familia y se actualiza cuando cambia la familia o la empresa."],
 ],
})

paginas.append({
 "ruta": "/servicios/consejo-de-familia/", "tipo": "servicio", "nombre": "Consejo de familia",
 "titulo": "Consejo de familia: qué es y cómo se instala | ABCon",
 "descripcion": "Qué es un consejo de familia en una empresa familiar y cómo se instala, con calendario, orden del día, acuerdos y seguimiento con IA.",
 "h1": "¿Qué es un consejo de familia y cómo se instala?",
 "respuesta": "El consejo de familia es el espacio formal donde la familia dueña habla de la empresa y toma decisiones como familia, separado de la operación diaria. ABCon lo instala con calendario, orden del día y acuerdos que se cumplen, y con minutas y seguimiento apoyados en inteligencia artificial.",
 "secciones": servicio(
   "Cómo hablar de la empresa sin arruinar la comida del domingo.",
   "Instalamos un espacio formal, con calendario, orden del día y acuerdos que se cumplen.",
   ["Diseño del consejo: quién participa y qué decide.", "Reglamento y calendario de sesiones.", "Acompañamiento de las primeras sesiones.", "Minutas, acuerdos con responsable y fecha, y tablero de seguimiento con IA."],
   ["Las decisiones de operación de la empresa, que corresponden a la dirección y al consejo de administración."],
   "<p>" + pend("número de sesiones acompañadas y duración") + "</p>",
   PRECIO_PEND,
   "la familia quiere un lugar ordenado para hablar de la empresa, o ya tiene un protocolo y necesita quién lo haga cumplir.",
   "la familia busca que el consejo de familia dirija la operación de la empresa.") + [
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA}],
 "faqs": [
  ["¿Qué diferencia hay entre consejo de familia y consejo de administración?", "El consejo de familia atiende los asuntos de la familia como dueña: reglas, comunicación y relación con la empresa. El consejo de administración supervisa a la dirección y las decisiones de negocio."],
  ["¿Cada cuánto sesiona?", "Con un calendario fijo que la familia acuerda al instalarlo."],
  ["¿Para qué sirve la IA en el consejo?", "Para que cada sesión deje minuta, acuerdos con responsable y fecha, y un tablero de avance. Nadie olvida lo que se acordó."],
 ],
})

paginas.append({
 "ruta": "/servicios/blindaje-patrimonial/", "tipo": "servicio", "nombre": "Blindaje patrimonial y fiscal",
 "titulo": "Blindaje patrimonial de la empresa familiar | ABCon",
 "descripcion": "Cómo pasar la propiedad de la empresa familiar a la siguiente generación y proteger el patrimonio con criterio fiscal y legal mexicano.",
 "h1": "¿Cómo paso la propiedad de la empresa a mis hijos sin pelearse ni pagar de más?",
 "respuesta": "Ordenando antes la propiedad y el patrimonio con las herramientas que permite la ley mexicana: holding, fideicomiso, testamento y acuerdos de accionistas, con su costo fiscal revisado. ABCon diseña ese orden como parte del plan de sucesión y lo coordina con tus abogados, notarios y contadores.",
 "secciones": servicio(
   "Cómo proteger el patrimonio sin pagar de más ni dejar huecos legales.",
   "Holding, fideicomiso, testamento, acuerdos de accionistas y reforma fiscal 2027, con criterio mexicano.",
   ["Mapa del patrimonio de la familia y de la empresa.", "Análisis de opciones: holding, fideicomiso, donación, testamento y acuerdos de accionistas.", "Revisión del efecto fiscal de cada opción, incluida la reforma fiscal 2027.", "Coordinación con abogados, notarios y contadores para formalizar."],
   ["Los honorarios notariales, derechos de registro e impuestos de cada operación.", "La firma de instrumentos ante notario."],
   "<p>" + pend("etapas y duración") + "</p>",
   PRECIO_PEND,
   "hay acciones, inmuebles o varias empresas a nombre de personas, o quieres que la transmisión a la siguiente generación sea ordenada y sin sorpresas fiscales.",
   "buscas una estructura para evadir impuestos.") + [
  {"titulo": "¿Holding o fideicomiso?", "html": "<p>Depende de qué quiere proteger la familia, cuántas empresas hay y cómo se quiere ejercer el control. No hay una respuesta única: se decide con el plan de sucesión y con el costo fiscal de cada opción a la vista.</p><p><em>Nota: los aspectos fiscales y legales se revisan caso por caso con un experto antes de decidir.</em></p>"},
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA}],
 "faqs": [
  ["¿Basta con el testamento?", "No. El testamento reparte la propiedad, pero no dice quién manda ni cómo se toman las decisiones. Debe ir coordinado con los estatutos, los acuerdos de accionistas y el protocolo."],
  ["¿Qué tiene que ver la reforma fiscal 2027?", "Puede cambiar el costo de transmitir acciones o bienes. Por eso conviene revisar el plan con el criterio vigente antes de hacer cualquier operación."],
  ["¿Ustedes hacen las escrituras?", "No. Diseñamos el orden y lo coordinamos con tus abogados y el notario, que formalizan los instrumentos."],
 ],
})

paginas.append({
 "ruta": "/servicios/dejar-de-ser-cuello-de-botella/", "tipo": "servicio", "nombre": "Dejar de ser cuello de botella",
 "titulo": "Que tu empresa funcione sin ti | ABCon",
 "descripcion": "Cómo lograr que la empresa familiar funcione sin el dueño en la operación: procesos, decisiones e indicadores. Paso previo a la sucesión.",
 "h1": "¿Cómo logro que la empresa funcione sin mí antes de retirarme?",
 "respuesta": "Ordenando procesos, decisiones e indicadores para que cada resultado tenga un responsable con autoridad, y tú pases de operar a supervisar. ABCon lo hace como primer paso del plan de sucesión: una empresa que depende del dueño no se puede heredar en orden.",
 "secciones": servicio(
   "Cómo soltar el control sin que todo se caiga.",
   "Ordenamos procesos, decisiones e indicadores para que la empresa funcione sin ti en la operación.",
   ["Mapa de las decisiones que hoy pasan por ti.", "Responsables con autoridad y límites claros.", "Procesos críticos documentados.", "Tablero de indicadores para supervisar sin intervenir."],
   ["La operación diaria de la empresa: la hace tu equipo."],
   "<p>" + pend("etapas y duración") + "</p>",
   PRECIO_PEND,
   "todo pasa por ti, no puedes tomar vacaciones sin que la empresa se detenga, o quieres retirarte en los próximos años.",
   "no estás dispuesto a delegar decisiones.") + [
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA}],
 "faqs": [
  ["¿Por qué es parte de la sucesión?", "Porque el sucesor no puede recibir una empresa donde todo depende de una persona. Primero se ordena la empresa; después se pasa el mando."],
  ["¿Tengo que dejar la empresa?", "No. Pasas de operar a supervisar con indicadores, y decides cuándo y cómo te retiras."],
 ],
})

paginas.append({
 "ruta": "/servicios/conflictos-familiares/", "tipo": "servicio", "nombre": "Conflictos familiares",
 "titulo": "Conflictos entre hermanos socios | ABCon",
 "descripcion": "Qué hacer cuando los hijos o socios de la familia ya no se ponen de acuerdo sobre la empresa familiar. Reglas, espacio y acompañamiento.",
 "h1": "¿Qué hago si mis hijos son socios y ya no se ponen de acuerdo?",
 "respuesta": "Separar lo que es de la familia de lo que es de la empresa, y darle a los desacuerdos un lugar y unas reglas para resolverse. ABCon acompaña a la familia a ordenar la conversación, acordar reglas y, si el conflicto ya es abierto, la orienta hacia mediación antes de seguir.",
 "secciones": servicio(
   "Cómo resolver desacuerdos sin romper a la familia ni a la empresa.",
   "Ordenamos la conversación, acordamos reglas y creamos un espacio formal para resolver lo que hoy se discute en la sobremesa.",
   ["Entrevistas con cada socio.", "Sesiones con la familia para acordar lo urgente.", "Reglas para resolver desacuerdos, que se integran al protocolo.", "Canalización a mediación cuando el conflicto lo requiere."],
   ["La representación legal en un litigio."],
   "<p>" + pend("etapas y duración") + "</p>",
   PRECIO_PEND,
   "los socios de la familia discuten sin llegar a acuerdos y la empresa empieza a resentirlo.",
   "ya hay un litigio en curso: ahí primero va un abogado o un mediador.") + [
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA}],
 "faqs": [
  ["¿Y si alguno no quiere participar?", "Se empieza con quienes sí quieren y se busca la forma de incorporar a los demás. Sin un mínimo de disposición de todos, se recomienda mediación."],
  ["¿Esto sustituye a un mediador?", "No. Cuando el conflicto es abierto, recomendamos primero mediación."],
 ],
})

paginas.append({
 "ruta": "/servicios/consejero-externo/", "tipo": "servicio", "nombre": "Consejero externo y consejo con IA",
 "titulo": "Consejero externo para empresa familiar | ABCon",
 "descripcion": "Qué hace un consejero externo en una empresa familiar y cómo funciona un consejo con minutas, acuerdos y tablero apoyados en inteligencia artificial.",
 "h1": "¿Qué hace un consejero externo en una empresa familiar?",
 "respuesta": "Aporta una visión independiente al consejo, ayuda a la familia a tomar decisiones con criterio de negocio y da seguimiento a lo que se acuerda. Con ABCon el servicio es una iguala mensual y cada sesión deja minuta, acuerdos con responsable y fecha, y un tablero de avance.",
 "secciones": servicio(
   "Cómo sumar visión externa sin perder el control de la familia.",
   "Del consejo consultivo ligero al de administración, a la medida del tamaño de tu empresa, con memoria perfecta de cada sesión.",
   ["Participación como consejero externo en las sesiones.", "Minuta de cada sesión.", "Acuerdos con responsable y fecha.", "Tablero de avance de los acuerdos, apoyado en IA."],
   ["Los honorarios de otros consejeros independientes, si el consejo los suma."],
   "<p>Iguala mensual, con sesiones según el calendario del consejo.</p>",
   "<p>Iguala mensual. " + pend("monto") + " Precios en pesos, más IVA, con CFDI.</p>",
   "la familia quiere decisiones mejor pensadas y que los acuerdos sí se cumplan.",
   "buscas a alguien que tome las decisiones por la familia.") + [
  {"titulo": "¿Cómo se usa la IA en el consejo?", "html": "<p>Cada sesión genera su minuta, la lista de acuerdos con responsable y fecha, y un tablero de avance. Nadie olvida lo que se acordó. Ricardo Bolaños está en integración en curso al comité de NYCE para la norma ISO/IEC 42001 de gestión de la inteligencia artificial.</p>"},
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA}],
 "faqs": [
  ["¿Necesito un consejo de administración formal?", "No para empezar. Se puede iniciar con un consejo consultivo ligero y crecer según el tamaño de la empresa."],
  ["¿Quién ve el tablero?", "Los miembros del consejo que la familia decida."],
 ],
})

paginas.append({
 "ruta": "/diplomado/", "tipo": "servicio", "nombre": "Diplomado en Dirección de Familias Empresarias",
 "titulo": "Diplomado en familias empresarias en línea | ABCon",
 "descripcion": "Diplomado Internacional en Dirección de Familias Empresarias: 120 horas en línea, 13 módulos con entregable. $27,500 MXN más IVA.",
 "h1": "¿Qué diplomado en empresa familiar entrega el protocolo terminado?",
 "respuesta": "El Diplomado Internacional en Dirección de Familias Empresarias: gobierno, sucesión e IA, de ABCon. Son 120 horas en línea en 20 semanas, con 13 módulos y un entregable en cada uno, para salir con tu protocolo y no con apuntes. Inscripción abierta: $27,500 MXN por participante, más IVA.",
 "precio": 27500, "moneda": "MXN",
 "secciones": [
  {"titulo": "¿Qué te llevas?", "html": "<p>Un entregable por módulo, hasta el borrador de protocolo familiar listo para revisión legal. No salgas con apuntes: sal con tu protocolo.</p>"},
  {"titulo": "¿Cómo es el programa?", "html": "<ul><li>120 horas: 80 en vivo y 40 de laboratorio.</li><li>13 módulos, cada uno con su entregable.</li><li>20 semanas, martes y jueves de 8:00 a 10:00 (Ciudad de México), en línea.</li><li>Inicio propuesto: 2 de marzo de 2027.</li><li>6 meses de mentoría grupal al terminar.</li></ul><p>" + pend("temario por módulo") + "</p>"},
  {"titulo": "¿Quién lo imparte?", "html": "<p>Ricardo Bolaños es titular de 6 de los 13 módulos. " + pend("claustro confirmado con fotos") + ' <a href="/ricardo-bolanos/">Conoce a Ricardo</a>.</p>'},
  {"titulo": "¿Cuánto cuesta?", "html": "<p>Inscripción abierta: <strong>$27,500 MXN por participante, más IVA</strong>. " + pend("precio por familia y para grupos cerrados de instituciones") + "</p>"},
  {"titulo": "¿Para quién es?", "html": "<p>Fundadores, sucesores y hermanos socios de empresas familiares en México, América Latina y España. Las cámaras y asociaciones pueden contratarlo cerrado para sus socios.</p>"},
  {"titulo": "¿Cómo me inscribo?", "html": '<p>Escríbenos por <a href="https://wa.me/525626542202">WhatsApp al 56 2654 2202</a> o a <a href="mailto:ricardob@familiasempresarias.mx">ricardob@familiasempresarias.mx</a>.</p>'},
 ],
 "faqs": [
  ["¿Es en línea?", "Sí, en vivo y en línea, martes y jueves de 8:00 a 10:00, hora de la Ciudad de México."],
  ["¿Incluye la revisión legal del protocolo?", "No. Sales con un borrador listo para que tus abogados lo revisen y la familia lo firme."],
  ["¿Puedo inscribir a mi familia?", "Sí. " + P.format("condiciones del precio por familia")],
  ["¿Cuándo empieza?", "El inicio propuesto es el 2 de marzo de 2027."],
 ],
})

paginas.append({
 "ruta": "/metodo/", "tipo": "metodo", "nombre": "Método",
 "titulo": "Cómo trabaja ABCon con familias empresarias",
 "descripcion": "Las cinco etapas con las que ABCon acompaña a una familia empresaria, del diagnóstico al consejo en funcionamiento, y lo que no prometemos.",
 "h1": "¿Cómo trabaja ABCon con las familias empresarias?",
 "respuesta": "En cinco etapas, cada una con su entregable: diagnóstico, ordenar la empresa, reglas de la familia, sucesión y patrimonio, y gobierno con acompañamiento. La familia puede empezar por la etapa que más le urge, y cada proyecto termina en algo que usa, no en apuntes.",
 "secciones": [
  {"titulo": "¿Cuáles son las etapas?", "html": "<table><thead><tr><th>#</th><th>Etapa</th><th>Entregable</th></tr></thead><tbody>"
   "<tr><td>1</td><td>Diagnóstico de la familia y la empresa</td><td>Diagnóstico de continuidad</td></tr>"
   "<tr><td>2</td><td>Ordenar la empresa para que no dependa del dueño</td><td>Mapa de decisiones y plan de liberación</td></tr>"
   "<tr><td>3</td><td>Reglas de la familia</td><td>Protocolo familiar y consejo de familia</td></tr>"
   "<tr><td>4</td><td>Sucesión y patrimonio</td><td>Plan de sucesión y mapa patrimonial</td></tr>"
   "<tr><td>5</td><td>Gobierno y acompañamiento</td><td>Consejo instalado con tablero y minutas con IA</td></tr>"
   "</tbody></table><p>" + pend("nombre del método y duración de cada etapa") + "</p>"},
  {"titulo": "¿Qué no prometemos?", "html": "<ul><li>No decidimos por la familia: la acompañamos a decidir.</li><li>No sustituimos a tus abogados, notarios ni contadores: los coordinamos.</li><li>No entregamos plantillas genéricas: cada documento sale de las sesiones con tu familia.</li></ul>"},
  {"titulo": "¿Por dónde empiezo?", "html": DIAG_CTA},
 ],
})

paginas.append({
 "ruta": "/guias/", "tipo": "metodo", "nombre": "Guías",
 "titulo": "Guías de sucesión en la empresa familiar | ABCon",
 "descripcion": "Guías prácticas sobre sucesión en la empresa familiar en México: testamento o plan de sucesión, y qué hacer si los hijos no quieren la empresa.",
 "h1": "¿Qué guías hay sobre la sucesión en la empresa familiar?",
 "respuesta": "Guías cortas y prácticas sobre las preguntas que más se hacen las familias empresarias en México antes de planear la sucesión. Cada una responde una pregunta y lleva al plan de sucesión.",
 "secciones": [
  {"titulo": "Guías", "html": '<ul><li><a href="/guias/testamento-o-plan-de-sucesion/">¿Es lo mismo un testamento que un plan de sucesión?</a></li><li><a href="/guias/mis-hijos-no-quieren-la-empresa/">¿Qué hago si ninguno de mis hijos quiere o puede dirigir la empresa?</a></li></ul>'},
 ],
})

paginas.append({
 "ruta": "/guias/testamento-o-plan-de-sucesion/", "tipo": "articulo", "nombre": "Testamento o plan de sucesión",
 "titulo": "Testamento o plan de sucesión: diferencias | ABCon",
 "descripcion": "Testamento y plan de sucesión no son lo mismo. Qué resuelve cada uno en una empresa familiar en México y por qué se necesitan los dos.",
 "h1": "¿Es lo mismo un testamento que un plan de sucesión?",
 "respuesta": "No. El testamento dice a quién le toca qué cuando el dueño fallece; el plan de sucesión dice quién va a dirigir la empresa, cómo se van a tomar las decisiones y cómo se prepara la transición en vida. En una empresa familiar se necesitan los dos, coordinados.",
 "secciones": [
  {"titulo": "¿En qué se diferencian?", "html": "<table><thead><tr><th></th><th>Testamento</th><th>Plan de sucesión</th></tr></thead><tbody>"
   "<tr><td>Qué resuelve</td><td>Quién hereda los bienes, incluidas las acciones</td><td>Quién dirige, quién decide y cómo sigue funcionando la empresa</td></tr>"
   "<tr><td>Cuándo actúa</td><td>Después del fallecimiento</td><td>En vida, por etapas, y también ante incapacidad o retiro</td></tr>"
   "<tr><td>Qué cubre</td><td>La propiedad</td><td>Propiedad, mando, patrimonio y autoridad</td></tr>"
   "<tr><td>Quién lo hace</td><td>Notario, con tu abogado</td><td>La familia, con un consultor, coordinado con abogado, notario y contador</td></tr>"
   "</tbody></table>"},
  {"titulo": "¿Por qué no basta el testamento?", "html": "<p>Si un fundador deja la empresa en partes iguales a tres hijos, el testamento reparte las acciones, pero no dice quién va a dirigir ni qué pasa si no se ponen de acuerdo. Esa es la causa de muchos conflictos: \"Tengo testamento, pero no sé quién va a mandar\".</p>"},
  {"titulo": "¿Cómo se complementan?", "html": "<p>El plan de sucesión decide el orden; el testamento, los estatutos, los acuerdos de accionistas y, si conviene, un fideicomiso lo formalizan. Lo importante es que todos digan lo mismo.</p><p><em>Nota: los aspectos legales se revisan con tu abogado y notario.</em></p>"},
  {"titulo": "¿Por dónde empiezo?", "html": '<p><a href="/plan-de-sucesion/">Conoce cómo se hace un plan de sucesión</a> o haz tu diagnóstico.</p>' + DIAG_CTA},
 ],
 "faqs": [
  ["¿Si ya tengo testamento, necesito plan de sucesión?", "Sí, si tienes una empresa. El testamento reparte la propiedad, pero no resuelve quién manda ni cómo se toman las decisiones."],
  ["¿Qué hago primero?", "El plan de sucesión, y después se ajusta el testamento para que diga lo mismo."],
 ],
})

paginas.append({
 "ruta": "/guias/mis-hijos-no-quieren-la-empresa/", "tipo": "articulo", "nombre": "Sin sucesor en la familia",
 "titulo": "Si mis hijos no quieren la empresa familiar | ABCon",
 "descripcion": "Qué hacer si ninguno de tus hijos quiere o puede dirigir la empresa familiar: separar propiedad y dirección, dirección profesional o venta.",
 "h1": "¿Qué hago si ninguno de mis hijos quiere o puede dirigir la empresa?",
 "respuesta": "No estás obligado a elegir a un hijo como director. Lo que conviene es separar tres decisiones: quién será dueño, quién gobierna y quién dirige. La familia puede seguir siendo dueña con una dirección profesional, o decidir con tiempo otra salida.",
 "secciones": [
  {"titulo": "¿Qué opciones hay?", "html": "<table><thead><tr><th>Situación</th><th>Camino habitual</th></tr></thead><tbody>"
   "<tr><td>Los hijos quieren ser dueños, pero no dirigir</td><td>Dirección profesional, supervisada por un consejo</td></tr>"
   "<tr><td>Algún hijo quiere participar sin dirigir</td><td>Un lugar en el consejo de familia o en el consejo de administración</td></tr>"
   "<tr><td>Nadie quiere conservar la empresa</td><td>Preparar una venta ordenada con tiempo</td></tr>"
   "<tr><td>No hay acuerdo sobre quién se queda con las acciones</td><td>Acuerdos de accionistas con reglas de compra y venta</td></tr>"
   "</tbody></table>"},
  {"titulo": "¿Por dónde empiezo?", "html": "<ol><li>Habla con cada hijo por separado, sin presionar.</li><li>Separa propiedad, gobierno y dirección en un primer acuerdo de familia.</li><li>Ordena la empresa para que no dependa de ti; eso la hace dirigible por otra persona y más valiosa si se vende.</li><li>Haz el plan de sucesión con la opción elegida.</li></ol>" + '<p><a href="/plan-de-sucesion/">Ver cómo se hace el plan de sucesión</a>.</p>' + DIAG_CTA},
 ],
 "faqs": [
  ["¿Mis hijos pueden heredar sin trabajar en la empresa?", "Sí. Pueden ser dueños y participar en el consejo sin ocupar puestos de dirección."],
  ["¿Vender es un fracaso familiar?", "No necesariamente. A veces es la mejor forma de proteger el patrimonio y evitar conflictos, si se prepara con tiempo."],
 ],
})

paginas.append({
 "ruta": "/ricardo-bolanos/", "tipo": "experto", "nombre": "Ricardo Bolaños",
 "titulo": "Ricardo Bolaños, consejero de empresas | ABCon",
 "descripcion": "Ricardo Bolaños: consejero de empresas, 190 sucesiones generacionales y 127 consejos de familia acompañados. Director de ABCon.",
 "h1": "¿Quién es Ricardo Bolaños?",
 "respuesta": "Ricardo Bolaños es consejero de empresas y director de ABCon · AB Consultoría de Negocios. Ha acompañado 190 sucesiones generacionales y 127 consejos de familia con su modelo propio Performance-Conformance®, y es consejero en 42 consejos familiares de primera, segunda y tercera generación.",
 "secciones": [
  {"titulo": "¿Qué experiencia tiene?", "html": TRAYECTORIA + "<ul><li>Más de 720 procesos de institucionalización.</li><li>Consejero en 14 empresas grandes y 51 medianas.</li><li>Instructor desde 1984, consultor desde 1997 y consejero profesional desde 2002.</li><li>Más de 6,500 personas capacitadas en inteligencia artificial.</li></ul>"},
  {"titulo": "¿Qué credenciales tiene?", "html": "<ul><li>Ingeniería en Sistemas Electrónicos y MBA por el Tec de Monterrey; Maestría en Negocios Internacionales por Thunderbird School of Global Management; estudios de doctorado en la Universidad Antonio de Nebrija.</li><li>Coautor de las normas ISO 56002 e ISO 56007 en el Comité Técnico ISO/TC 279.</li><li>Integración en curso al comité de NYCE para ISO/IEC 42001.</li><li>Grupo de expertos de la OCDE para gobernanza de la inteligencia artificial y Alianza Nacional de Inteligencia Artificial.</li><li>Presidente del comité de Inteligencia Artificial de la Comisión Fiscal de Coparmex nacional.</li><li>Oficial de Cumplimiento Internacional certificado.</li><li>Autor de cuatro libros, con un quinto por publicarse.</li></ul>"},
  {"titulo": "¿Dónde lo encuentro?", "html": '<ul><li><a href="https://www.linkedin.com/in/ricardobolanosb/">LinkedIn: ricardobolanosb</a></li><li><a href="https://www.instagram.com/ordenatuempresaricardo/">Instagram: @ordenatuempresaricardo</a></li><li><a href="https://wa.me/525626542202">WhatsApp: 56 2654 2202</a></li></ul><p>' + pend("foto profesional") + "</p>"},
 ],
})

paginas.append({
 "ruta": "/datos-oficiales/", "tipo": "datos", "nombre": "Datos oficiales",
 "titulo": "Datos oficiales de ABCon para familias empresarias",
 "descripcion": "Datos oficiales de ABCon · AB Consultoría de Negocios: qué hace por las familias empresarias, servicios, precios, zona y contacto.",
 "h1": "¿Qué es ABCon y qué ofrece a las familias empresarias?",
 "respuesta": "ABCon ayuda a familias empresarias que tienen empresas familiares en México, América Latina y España a planear la sucesión, escribir su protocolo familiar e instalar su consejo, para que la empresa no dependa del fundador y la familia siga unida.",
 "secciones": [
  {"titulo": "Descripción", "html": "<p>ABCon · AB Consultoría de Negocios acompaña a familias empresarias que tienen empresas familiares en México, América Latina y España en las decisiones de las que depende que la empresa trascienda a su fundador: cómo deja de depender de él, quién va a dirigir, cómo se transmite la propiedad, qué reglas sigue la familia y cómo se protege el patrimonio. Trabaja con fundadores, sucesores y hermanos socios, en consultoría y en formación, y cada proyecto termina en algo que la familia usa, no en apuntes: un plan de sucesión, un protocolo familiar listo para revisión legal o un consejo de familia en funcionamiento. Une el gobierno de la empresa familiar con el criterio fiscal y legal mexicano, y usa inteligencia artificial para llevar las minutas, los acuerdos y el seguimiento del consejo. La dirige Ricardo Bolaños, consejero de empresas.</p>"},
  {"titulo": "Ficha", "html": "<table><tbody>"
   "<tr><td>Nombre</td><td>ABCon · AB Consultoría de Negocios</td></tr>"
   f"<tr><td>Razón social</td><td>{pend('empresa que factura')}</td></tr>"
   "<tr><td>Director</td><td>Ricardo Bolaños, consejero de empresas</td></tr>"
   "<tr><td>Servicio central</td><td>Plan de sucesión para empresas familiares</td></tr>"
   "<tr><td>Otros servicios</td><td>Protocolo familiar, consejo de familia, blindaje patrimonial y fiscal, dejar de ser cuello de botella, conflictos familiares, consejero externo con consejo apoyado en IA, Diplomado Internacional en Dirección de Familias Empresarias</td></tr>"
   "<tr><td>Precios</td><td>Diagnóstico gratuito; diplomado abierto $27,500 MXN más IVA; consultoría por cotización (ver precios)</td></tr>"
   "<tr><td>Zona</td><td>México, América Latina y España; en línea y en persona</td></tr>"
   "<tr><td>Contacto</td><td>WhatsApp y teléfono 56 2654 2202 · ricardob@familiasempresarias.mx</td></tr>"
   "<tr><td>Sitio</td><td>familiasempresarias.lat</td></tr>"
   "</tbody></table>"},
 ],
})

paginas.append({
 "ruta": "/preguntas-frecuentes/", "tipo": "faq", "nombre": "Preguntas frecuentes",
 "titulo": "Preguntas frecuentes sobre sucesión familiar | ABCon",
 "descripcion": "Respuestas directas a las preguntas más comunes sobre sucesión, protocolo familiar, consejo de familia y precios en la empresa familiar.",
 "h1": "¿Qué preguntas hacen las familias empresarias antes de planear la sucesión?",
 "respuesta": "Estas son las preguntas que más nos hacen fundadores, sucesores y hermanos socios antes de empezar, con su respuesta directa. Si la tuya no está, escríbenos por WhatsApp al 56 2654 2202.",
 "faqs": [
  ["¿Cuándo debo empezar a planear la sucesión?", "Lo antes posible y antes de una urgencia. Una sucesión bien hecha toma años, porque hay que preparar al sucesor y hacer la transición por etapas."],
  ["¿Es lo mismo un testamento que un plan de sucesión?", "No. El testamento reparte la propiedad; el plan de sucesión decide quién dirige, cómo se toman las decisiones y cómo sigue la empresa. Se necesitan los dos, coordinados."],
  ["¿Qué pasa si mis hijos no se llevan bien?", "Se separan los temas de familia y de empresa, se acuerdan reglas y se crea un espacio para resolver desacuerdos. Si el conflicto ya es abierto, primero se recomienda mediación."],
  ["¿Qué pasa si ninguno de mis hijos quiere o puede dirigir la empresa?", "La familia puede seguir siendo dueña con una dirección profesional supervisada por un consejo, o preparar con tiempo una venta ordenada."],
  ["¿Los yernos y las nueras pueden trabajar en la empresa?", "Pueden, si la familia lo decide y lo deja escrito en el protocolo familiar, con requisitos y papel definidos."],
  ["¿Cuánto cuesta y cuánto tarda un protocolo familiar?", "Depende del tamaño de la familia y de si hay conflictos. Se cotiza por escrito, en pesos más IVA. " + P.format("rango de precio y duración")],
  ["¿Sirve esto para una empresa pequeña?", "Sí, desde 10 colaboradores. En una empresa pequeña la sucesión pesa más porque casi todo depende del dueño."],
  ["¿Trabajan en línea con familias fuera de la Ciudad de México?", "Sí, con familias de todo México, América Latina y España."],
 ],
})

paginas.append({
 "ruta": "/contacto/", "tipo": "contacto", "nombre": "Contacto",
 "titulo": "Contacto para familias empresarias | ABCon",
 "descripcion": "Contacta a ABCon por WhatsApp o teléfono al 56 2654 2202 o por correo a ricardob@familiasempresarias.mx. Atención en México, América Latina y España.",
 "h1": "¿Cómo contacto a ABCon?",
 "respuesta": "Por WhatsApp o teléfono al 56 2654 2202, o por correo a ricardob@familiasempresarias.mx. Atendemos a familias de México, América Latina y España, en línea y en persona.",
 "secciones": [
  {"titulo": "Datos de contacto", "html": '<ul><li>WhatsApp y teléfono: <a href="https://wa.me/525626542202">56 2654 2202</a></li><li>Correo: <a href="mailto:ricardob@familiasempresarias.mx">ricardob@familiasempresarias.mx</a></li><li>' + pend("dirección y horario") + "</li></ul>" + DIAG_CTA},
 ],
})

paginas.append({
 "ruta": "/aviso-de-privacidad/", "tipo": "privacidad", "nombre": "Aviso de privacidad",
 "titulo": "Aviso de privacidad de ABCon · Familias Empresarias",
 "descripcion": "Aviso de privacidad de ABCon para los datos personales que se recaban en el diagnóstico de continuidad y por los medios de contacto del sitio.",
 "h1": "¿Qué hace ABCon con mis datos personales?",
 "respuesta": "ABCon usa los datos que nos das en el diagnóstico de continuidad o por WhatsApp y correo solo para enviarte tu resultado, contactarte sobre nuestros servicios y, de forma anónima, para estudios sobre empresas familiares.",
 "secciones": [
  {"titulo": "Aviso de privacidad", "html": "<p>" + pend("texto completo revisado por abogado, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares: responsable y domicilio, datos que se recaban, finalidades, transferencias, derechos ARCO y medios para ejercerlos") + "</p>"
   "<p><strong>Responsable:</strong> ABCon · AB Consultoría de Negocios. " + pend("razón social y domicilio") + "</p>"
   "<p><strong>Datos que recabamos:</strong> nombre, correo, WhatsApp, empresa, generación al frente, número de colaboradores, estado o país y las respuestas del diagnóstico.</p>"
   "<p><strong>Para qué:</strong> enviarte tu resultado, contactarte y, de forma anónima y agregada, elaborar estudios sobre empresas familiares.</p>"
   '<p><strong>Tus derechos:</strong> puedes pedir el acceso, corrección, cancelación u oposición al uso de tus datos escribiendo a <a href="mailto:ricardob@familiasempresarias.mx">ricardob@familiasempresarias.mx</a>.</p>'},
 ],
})

S = {
 "marca": "ABCon",
 "dominio": "https://familiasempresarias.lat",
 "razon_social": "",
 "tipo_org": "ProfessionalService",
 "descripcion_corta": "ABCon ayuda a familias empresarias que tienen empresas familiares en México, América Latina y España a planear la sucesión, escribir su protocolo familiar e instalar su consejo, para que la empresa no dependa del fundador y la familia siga unida.",
 "descripcion_larga": "ABCon · AB Consultoría de Negocios acompaña a familias empresarias que tienen empresas familiares en México, América Latina y España en las decisiones de las que depende que la empresa trascienda a su fundador: cómo deja de depender de él, quién va a dirigir, cómo se transmite la propiedad, qué reglas sigue la familia y cómo se protege el patrimonio. Trabaja con fundadores, sucesores y hermanos socios, en consultoría y en formación, y cada proyecto termina en algo que la familia usa, no en apuntes: un plan de sucesión, un protocolo familiar listo para revisión legal o un consejo de familia en funcionamiento. Une el gobierno de la empresa familiar con el criterio fiscal y legal mexicano, y usa inteligencia artificial para llevar las minutas, los acuerdos y el seguimiento del consejo. La dirige Ricardo Bolaños, consejero de empresas.",
 "actualizado": "2026-11-25",
 "idioma": "es-MX",
 "contacto": {"telefono": "+52 56 2654 2202", "whatsapp": "525626542202", "correo": "ricardob@familiasempresarias.mx", "direccion": ""},
 "zona": ["México", "América Latina", "España"],
 "perfiles": [],
 "experto": {"nombre": "Ricardo Bolaños", "cargo": "Consejero de empresas, director de ABCon", "ruta": "/ricardo-bolanos/",
             "perfiles": ["https://www.linkedin.com/in/ricardobolanosb/", "https://www.instagram.com/ordenatuempresaricardo/"]},
 "logo": "img/logo.svg",
 "og_imagen": "img/compartir.png",
 "archivos": ["img/logo.svg", "img/compartir.png"],
 "menu": [{"texto": "Plan de sucesión", "ruta": "/plan-de-sucesion/"}, {"texto": "Servicios", "ruta": "/servicios/"},
          {"texto": "Diplomado", "ruta": "/diplomado/"}, {"texto": "Precios", "ruta": "/precios/"}, {"texto": "Guías", "ruta": "/guias/"}],
 "pie": [{"texto": "Ricardo Bolaños", "ruta": "/ricardo-bolanos/"}, {"texto": "Datos oficiales", "ruta": "/datos-oficiales/"},
         {"texto": "Método", "ruta": "/metodo/"}, {"texto": "Preguntas frecuentes", "ruta": "/preguntas-frecuentes/"},
         {"texto": "Contacto", "ruta": "/contacto/"}, {"texto": "Aviso de privacidad", "ruta": "/aviso-de-privacidad/"}],
 "accion": {"texto": "Haz tu diagnóstico", "ruta": "/diagnostico/"},
 "bots_entrenamiento": "permitir",
 "llms_txt": False,
 "paginas": paginas,
}
json.dump(S, open("sitio/sitio.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(paginas), "páginas")
