# familiasempresarias.lat

- fuente/: sitio.json (textos), estilo.css, build.py, img/
- articulos/: un Word por artículo (módulo de artículos, github.com/ricardob-cloud/modulo-articulos, versión v1.0)
- articulos.json: categorías, llamada a la acción e índice de artículos
- .github/workflows/publicar.yml: en cada cambio arma el sitio y deja el paquete en Actions; si existen los secretos FTP_SERVIDOR, FTP_USUARIO y FTP_CONTRASENA, lo sube al servidor (public_html de famemlat)
