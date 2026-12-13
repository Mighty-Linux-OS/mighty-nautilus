# Publicación APT de Mighty Nautilus

El primer flujo publica los cuatro binarios y el paquete fuente revisados para Debian 13 amd64.
Los nombres, versiones y SHA-256 aceptados están en `defaults/nautilus/pin/lock.json`.
El flujo se ejecuta manualmente desde la rama principal. Debian sigue resolviendo sus dependencias
y puede sustituir Nautilus cuando tenga una versión superior.

## Preparación local

Para generar el repositorio en un equipo con Python 3, apt-ftparchive, dpkg y GnuPG:

```sh
python3 scripts/build-apt-repository.py --inputs local-inputs --output apt \
  --fingerprint HUELLA_COMPLETA_DE_LA_CLAVE
```

La carpeta `local-inputs/mighty-nautilus-pin/` contiene los archivos bloqueados al preparar este
repositorio local. Está excluida de Git. En otro clon se puede reconstruir a partir de los archivos
de la Release revisada. El directorio de salida debe ser nuevo. El script genera y comprueba
`InRelease` y `Release.gpg`, conserva los índices binario y fuente y exporta la clave pública.
Se puede proporcionar `MIGHTY_APT_SIGNING_PASSPHRASE` para una clave protegida en ejecución no interactiva.

## GitHub cuando se publique

1. En el repositorio de Nautilus, creá una GitHub Release con los siete archivos del lock.
2. Activá GitHub Pages con GitHub Actions como origen. En el entorno `github-pages`, configurá el
   secret `MIGHTY_APT_SIGNING_KEY` con la clave de firma exportada, `MIGHTY_APT_SIGNING_PASSPHRASE`
   si está protegida y la variable `MIGHTY_APT_SIGNING_FINGERPRINT` con la huella completa.
3. Ejecutá **Publish Mighty APT repository** con el tag de la Release. El artefacto de Pages contiene
   el repositorio firmado. Compartí la huella por un canal confiable antes de darlo de alta en clientes.

Configuración Deb822 para una instalación Debian 13 que elija habilitar el canal:

```deb822
Types: deb
URIs: https://TU-USUARIO.github.io/mighty-nautilus/
Suites: trixie
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/mighty-archive-keyring.gpg
```

El archivo de `Signed-By` debe contener la clave pública que coincida con la huella publicada.
La detección de nuevas fuentes Debian y las pruebas de actualización en GNOME quedan para la
siguiente etapa del flujo.
