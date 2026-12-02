# Portal KOA · versión 4 — fachada por apartamentos

Diciembre de 2026. Estado: **propuesta, sin construir**. Reemplaza la cuadrícula de bajadas y celdas de la versión 3 en la sección Fachadas. No cambia áreas comunes, apartamentos (muros interiores) ni locales y depósitos.

## 1. Motivo

La cuadrícula de 744 celdas (fachada × bajada × piso) resultó imposible de usar en sitio: una celda no dice a qué apartamento corresponde. La fachada se pasa a dibujar como se ve el edificio: por apartamentos, con sus ventanas, balcones y dilataciones.

## 2. Qué se registra

### 2.1 Caras

| Cara | Descripción | Apartamentos por piso (2 a 11) | Piso 1 |
|---|---|---|---|
| F1 | Entrada, eje H | 01, 02, 04, 06 | 101, 102, 104 + acceso/admón/local 1 |
| F2 | Oriental, eje 9 | 06 (costado, muro ciego), 07, 09, 11 | local 1, 107, 109, 111 |
| F3 | Testero norte, eje A | 11, 12 | 111, 112 |
| F4 | Interior del ala, eje 7 (desde la terraza) | 12, 10, 08 | 112, 110 + portería |
| F5 | Interior de la base, eje F (desde la terraza) | 05, 03 | 105, 103 |
| F6 | Testero occidental, eje 1 | 01 | 101 + terraza |
| F7 | Frente diagonal a la vía a Montenegro | — (local comercial 2 y borde de la terraza) | — |

Verificado contra los planos de la licencia (plantas de piso 1, piso 2 y piso tipo 3 a 11, y las cuatro fachadas): el costado oriental del 06 es muro ciego (sus ventanas dan a F1) y entre el 06 y el 07 hay un vacío con vigas (franja `F2-FR2`); las aberturas del 08 dan solo a F4; en F5 la franja junto al eje 7 lleva la ventana de la alcoba principal del 05; en piso 1, bajo el 08, están la portería y el hall (F4); el piso 2 es igual al piso tipo, salvo que el 206 tiene terraza sobre el acceso en lugar de balcón.

### 2.2 Fichas (elementos de inspección)

| Tipo | Código | Cantidad |
|---|---|---|
| Apartamento por cara (pisos 2 a 11: 16 por piso) | `F1-A1102` | 160 |
| Apartamento por cara, piso 1 | `F1-A102` | 13 |
| Franja azul (altura completa; el daño indica el piso) | `F1-FR1` | 12 |
| Remate de cubierta, uno por cara | `F1-REM` | 6 |
| Tramos de piso 1 que no son apartamento | `F1-T1` | 4 |
| Tramos de sótano a la vista (F2 y F3) | `F2-S1` | 3 |
| Tramos del frente F7 | `F7-T1` | 7 |
| **Total fachada** | | **205** |

### 2.3 Partes dentro de cada ficha de apartamento

Cada daño lleva un campo nuevo **parte**: muro · ventana 1, 2, 3 · ventanal con baranda · puerta-ventana · balcón (antepecho) · balcón (borde inferior) · dilatación superior · panel gris. La lista de partes de cada apartamento sale de la tabla de aberturas tomada de los planos de fachada (editable por la administración).

Código de daño: `F1-A1102-D1`. Se marca con tiza y queda estampado en la foto, igual que hoy.

La dilatación doble de placa se registra como parte "dilatación superior" del apartamento que queda debajo de ella. Las dilataciones dobles verticales se registran en la franja azul contigua.

## 3. Cambios en la aplicación

1. **Sección Fachadas:** selector de caras F1 a F7; plano de ubicación (ya existe); alzado por apartamentos con color de estado y número de daños; al tocar un apartamento se abre su ficha.
2. **Ficha:** dibujo del apartamento con sus partes; se toca la parte y se agrega el daño con los mismos campos de hoy (tipo, severidad, atribución, medidas, reparación, cantidad, fotos). Los daños típicos se filtran según la parte.
3. **Cuadrícula de fachadas en Administración:** se reemplaza por la tabla de caras, apartamentos y aberturas.
4. **Informe:** el plano de daños de cada cara pasa a ser el alzado por apartamentos; el detalle se agrupa por apartamento ("qué hay que corregir por fuera del 1102"). Se agrega un listado por apartamento que une la cara exterior con el muro interior de fachada ya registrado.
5. **CSV:** columnas nuevas "cara", "apartamento" y "parte".
6. **Zona común (jacuzzi, espejo de agua, parque, gimnasio):** sigue en áreas comunes; no pasa a fachada.

## 4. Cambios para el técnico en cuerda

- El descenso es por **línea de apartamentos** de una cara (por ejemplo, F1 línea 02: 1102, 1002 … 102), o por franja azul.
- En cada parada: dibujo del apartamento; el técnico toca la parte dañada, elige el tipo, toma foto general y de detalle, anota medidas y nota de voz. "Sin daño" exige una foto. "No se pudo revisar" pide el motivo.
- La dilatación superior aparece como una parte más del apartamento.
- Sigue funcionando sin señal y el ingeniero clasifica después ("por clasificar").
- En líneas de apartamentos anchos (3 ventanas y balcón) puede hacer falta más de un descenso; la ficha queda abierta hasta completar todas sus partes.

## 5. Efecto en los porcentajes

| Sección | Hoy (elementos) | Hoy (peso) | Versión 4 (elementos) | Versión 4 (peso) |
|---|---|---|---|---|
| Fachadas | 744 | 68,4 % | 205 | 37,3 % |
| Apartamentos (2 muros) | 260 | 23,9 % | 260 | 47,4 % |
| Áreas comunes | 71 | 6,5 % | 71 | 12,9 % |
| Locales y depósitos | 13 | 1,2 % | 13 | 2,4 % |
| **Total** | **1.088** | | **549** | |

- El avance **por sección** no cambia: lo ya registrado en áreas comunes y apartamentos conserva su porcentaje dentro de su sección.
- El avance **general** sube sin registrar nada nuevo, porque el total baja de 1.088 a 549. Con los 102 registros con datos que había el 2 de diciembre, el tope pasa de 9,4 % a 18,6 %. Es un cambio de base de cálculo, no trabajo adicional; se dejará una nota fechada en el informe y en la auditoría.
- El avance general cuenta elementos, no esfuerzo. Si se quiere que refleje esfuerzo, se puede añadir un avance ponderado por sección (opcional, no incluido).

## 6. Reglas para no romper nada

1. Copia de seguridad completa (servidor y Drive) antes de instalar.
2. No se toca ningún identificador existente: áreas comunes (`p11-cielo`…), apartamentos (`a1102-pasillo`, `a1102-fachada`), locales y depósitos.
3. Las fichas nuevas usan identificadores nuevos (`F1-A1102`…) que no chocan con los anteriores.
4. Los 7 registros vacíos de la cuadrícula anterior no se borran: quedan en el servidor y dejan de mostrarse.
5. El servidor acepta para el rol de captura el formato nuevo de identificadores, además del anterior.
6. La numeración de fotos, las versiones, la auditoría y el respaldo no cambian.
7. Pruebas automáticas actualizadas (servidor y portal) y una prueba con una copia de los datos reales antes de instalar.
8. La presentación y los videos mencionan 1.088 elementos y la cuadrícula por celdas: quedan desactualizados y habría que regenerarlos.

## 7. Fuera de alcance

Posición exacta a escala de ventanas y balcones; fotos del dron como fondo del alzado; avance ponderado por esfuerzo.
