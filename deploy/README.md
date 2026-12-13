# Publicar la web del curs

La web és estàtica (`build/web/`, generada amb `build.py`). En el servidor, cada publicació va a una carpeta nova dins de `releases/` i l'enllaç `current` apunta a la vigent. Es conserven les cinc últimes versions.

```bash
CURS_SSH=usuari@servidor CURS_DIR=/ruta/del/curs CURS_PORT=22 deploy/publica.sh
CURS_SSH=… CURS_DIR=… deploy/publica.sh --rollback   # torna a la versió anterior
```

L'script no publica si hi ha canvis sense confirmar en el contingut, les imatges, `web/` o `build.py`, i en acabar comprova que les pàgines responen.

## nginx

Dins del `server` d'EduHoot, abans de `location /`, de manera que el curs es veja encara que EduHoot estiga en manteniment:

```nginx
location = /curs { return 301 /curs/; }
location ^~ /curs/ {
    alias /ruta/del/curs/current/;
    index index.html;
    try_files $uri $uri/ =404;
    charset utf-8;
    add_header X-Content-Type-Options nosniff always;
    add_header Cache-Control "public, max-age=300" always;
    location ~* \.(?:png|jpe?g|webp|svg|css)$ {
        add_header X-Content-Type-Options nosniff always;
        add_header Cache-Control "public, max-age=86400" always;
    }
}
```
