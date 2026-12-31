# Kit del plan semanal (@nubilait, Instagram y TikTok)

Todo con el estilo vigente: `nit-feed-instagram` y `nit-tiktok-variantes`. No necesita la compu de Franco ni créditos de HeyGen.

## Placas, carruseles, fotos de TikTok e historias
Desde `kit/`: `python3 placas/placas.py piezas.json salida/` (Playwright con Chromium y Pillow). `piezas.json` es una lista; `ejemplo-gen.py` muestra cómo se arma. Tipos:
- `foto` y `pastel`: portada, publicidad o feriado. `imagen`, `l1`, `l2`, `bajada`, `pie`, `color`; `sobria: 1` saca el botón (fechas sensibles); `tapa: 1` limpia el fondo detrás del logo; `alto: 1920` para vertical; `logo_y` baja el logo (300 en portadas de reel, para que entre en el recorte 3:4).
- `interior`: placa interior con tarjeta (`n`, `titulo`, `texto`, `fuente`).
- `par`: «Se va / Se queda».
- `historia`: aviso con la portada adentro (`portada`, `l1`, `l2`).
Colores: celeste, manteca, verde, lavanda, rosa.

## Videos de chat POV (15,5 s)
`python3 placas/chat_pov.py guion.json media/t-1229-C-codigo-soporte/final.mp4 salida.mp4` y `--portada portada.jpg`. El audio sale de ese final.mp4 y tiene los efectos en tiempos fijos: respetá los segundos de los guiones de `guiones-chat/`. Largos: globo de chat hasta 24 letras por línea, título de portada hasta 20.

## Imágenes de Higgsfield
Generalas con `model: auto` (0,75 créditos cada una), de a 4. Si el entorno no puede bajar los links de cloudfront: en `sandbox_exec` de Higgsfield bajalas, pasalas a JPG de 1080 px y menos de 126 KB, y pedilas con `image_paths` de a 4; quedan guardadas como archivo.

## Publicación
Subir a `media/<pieza>/` y usar links `raw.githubusercontent.com`. Instagram con imágenes de IA: `platformSpecificData.isAiGenerated: true`. TikTok no permite avisar que hay IA en los posts de fotos: ahí no van personas ni escenas realistas generadas, solo placas pastel.
Feriados 2027: `media/feriados-2027/` (ya programados en Zernio).
