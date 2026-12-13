# Mighty Nautilus

[**Mighty Linux OS**](https://github.com/Mighty-Linux-OS) · Linux 4 everyone

Parches para Nautilus 48.3 de Debian que permiten fijar elementos locales, destacar carpetas y transferir archivos entre pestañas. Incluye la integración de comparación con Meld.

## Primeros pasos

Ejecutá las pruebas de preparación de paquetes antes de considerar una compilación.

```sh
python3 -m unittest discover -s tests -v
```

Verificá la versión exacta y los hashes de los insumos. El flujo de publicación APT es manual. Las claves de firma se gestionan fuera del repositorio.

[Receta y límites](defaults/nautilus/pin/README.md) · [Publicación APT](APT.md) · [Integración con Meld](app/files/)

## Licencia y responsabilidad

El [código propio](LICENSE) se distribuye bajo la [GPL versión 3 o posterior](COPYING). Nautilus, los cambios de Debian y Meld conservan sus licencias y avisos originales. Los parches se aplican a las versiones indicadas en la receta.

Mighty es una distribución personal. La instalación y el uso quedan bajo la exclusiva responsabilidad de quien utiliza el software. Se ofrece sin garantías. En la medida permitida por la legislación aplicable, los autores y colaboradores no responden por daños derivados de su uso. Consultá los apartados 15 a 17 de la licencia.
