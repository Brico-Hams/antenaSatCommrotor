# Fuentes, licencias y procedencia
| Elemento | Origen | Licencia | Uso |
|---|---|---|---|
| Sgp4-Library | github.com/Hopperpop/Sgp4-Library | MIT | dependencia del firmware (no se copia) |
| FastAccelStepper | github.com/gin66/FastAccelStepper | MIT | dependencia del firmware |
| TinyGPSPlus | mikalhart/TinyGPSPlus | LGPL-2.1 | dependencia del firmware |
| Hybrid_Couplers | github.com/SatcomRadio/Hybrid_Couplers | MIT | placas de terceros que se compran/fabrican; no se copian aquí |
| KX4Z series | nf4rc.club (Gordon Gibby) | no declarada | dimensiones de yagi usadas como punto de partida; los PDF no se redistribuyen |
| Diplexor BRICOHAMS 72×40 y Rev A BNC 25 W | trabajo previo del usuario (`C:\HamRadio\BricoHam\duplexor`) | del usuario | Gerbers copiados en `hardware/diplexer/` |
| TLE | CelesTrak, AMSAT, PE0SAT | datos públicos | descargados por el dispositivo en uso |
| Código y CAD originales de este repo | este repo | MIT (software) / CERN-OHL-S-2.0 (hardware) | `LICENSES/` |
| Catálogo de frecuencias | documentos del proyecto del usuario, oct. 2026, y tabla de KX4Z | — | **verificar con AMSAT antes de transmitir** |

No se ha copiado geometría de la ficha comercial AV2040-2 (Cults, licencia *PU / No IA*) ni de repositorios sin licencia declarada.

## Referencias del rotor

- [SARCNET Mk1](https://www.sarcnet.org/mini-satellite-antenna-rotator-mk1.html), [Mk2](https://www.sarcnet.org/mini-satellite-antenna-rotator-mk2.html) y [planos Mk2a](https://www.sarcnet.org/files/rotator2/Rotator%20MkII%20construction.pdf). SARCNET facilita el firmware compartido Rotator7 mediante su [formulario de solicitud](https://www.sarcnet.org/msar-request.html).
- [SARCTRAC Earth](https://www.sarcnet.org/sarctrac-earth.html) y [SARCTRAC Space](https://www.sarcnet.org/sarctrac-space.html) enlazan [Hamlib](https://github.com/Hamlib/Hamlib) y [com0com](https://sourceforge.net/projects/com0com/), referencias para el control desde PC.
- [Caja impresa de HA4BM](https://www.thingiverse.com/thing:3623601), enlazada desde Mk1.
- [Bibliografía previa de antenaSatCommrotor](../../docs/SOURCES.md), con las revisiones consultadas de LibreSat y del diplexor. El [análisis de PortableSatLite](REFERENCE-ANALYSIS.md) recoge qué se aprovechó de cada diseño.
- [Catálogo de proyectos SARCNET](../../docs/SARCNET-PROJECTS.md), con sus aportes a antenas, rotores y aplicaciones.
