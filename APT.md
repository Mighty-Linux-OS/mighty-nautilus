# Actualizaciones de Mighty Nautilus

[El proyecto Mighty APT](https://github.com/Mighty-Linux-OS/mighty-apt) mantiene el canal experimental de Debian 13 y la comprobación programada de fuentes. Consultá su README antes de habilitar un canal. La receta base de este repositorio se conserva en `defaults/nautilus/pin/`.

## Política de firma

La firma se realiza fuera de GitHub. No se deben cargar claves privadas, contraseñas ni respaldos del llavero en el repositorio o en Actions. La antigua tarea manual de publicación fue retirada.

El flujo de compilación valida los scripts y las pruebas de integridad. Cuando cambia la fuente de Debian se prepara un candidato separado. Revisá en un entorno descartable las operaciones sobre archivos y pestañas antes de aprobarlo. Conservá los binarios, las fuentes correspondientes y los hashes juntos.

## Prueba local

Con los insumos correctos en una carpeta local excluida de Git, verificá las versiones y sumas contra el archivo de referencia. El siguiente comando usa una carpeta temporal nueva.

```sh
dest=$(mktemp -d)
python3 scripts/stage-nautilus-pin.py --inputs local-inputs --packages "$dest/packages" --target "$dest/stage"
```
