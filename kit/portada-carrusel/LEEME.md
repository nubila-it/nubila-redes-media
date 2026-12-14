# Portada de carrusel: foto realista + título clickbait

Regla de Nubila IT desde el 14/12/2026, para **todos los carruseles** (Instagram y TikTok), los nuevos y los que ya están programados.

## Qué lleva la portada (primer ítem del carrusel)

- **Foto realista** a pantalla completa que muestre de qué trata el carrusel: una persona real en una situación del tema (un comerciante con el celular lleno de mensajes, alguien asustado frente a la compu, un dueño de negocio en la playa). Estilo foto de iPhone, ambiente argentino, sin texto ni logos dentro de la foto. Se genera en Higgsfield (modelo `auto`, `aspect_ratio` 4:5).
- **Título MUY clickbait**, en mayúsculas, de 10 palabras como máximo, que dé ganas de deslizar: curiosidad, miedo a perderse algo, algo que «no te cuentan». Tiene que poder cumplirse con lo que dice el carrusel: no se inventan datos ni promesas.
  - Ejemplos: «SI TENÉS UN NEGOCIO, ESTO TE PASÓ **HOY**», «ASÍ **TE ROBAN LAS CUENTAS** CON TU CONTRASEÑA DE SIEMPRE», «LAS GRANDES EMPRESAS **NO QUIEREN** QUE SEPAS ESTO», «¿TE DEJARON **1 ESTRELLA**? NO RESPONDAS SIN VER ESTO».
  - 1 a 3 palabras clave en amarillo `#FFC83D`, con la misma fuente (una sola tipografía por oración).
- Chip del tema arriba a la izquierda, logo «Nubila IT» (nube y letras en blanco) arriba a la derecha, `www.nubilait.com` y «Deslizá →» abajo.
- La **historia de aviso** del carrusel usa esta misma portada («NUEVO EN EL FEED»).

## Cómo se arma

```
python3 portada.py piezas.json salida/
```

Ver el formato de `piezas.json` al principio de `portada.py`. Las fuentes Manrope y el logo están en `kit/`.
Revisar las portadas a ojo antes de subirlas: que la palabra resaltada no quede sola en una línea y que la cara de la foto no quede tapada por el título.

En Zernio, la portada (imagen) reemplaza al primer ítem del carrusel; el resto de las placas queda igual.
