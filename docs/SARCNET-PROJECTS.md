# Proyectos SARCNET y aplicación a BricoHams

Inventario del [índice de proyectos](https://www.sarcnet.org/projects.html) y su menú, consultados el 12 de noviembre de 2026. El índice enumera dos veces Loop Antenna y el menú añade SARCTRAC Mk5. El catálogo recoge 38 proyectos distintos. La última columna identifica el uso técnico en cada repositorio. Los cambios aplicados y sus pruebas se registran en el repositorio correspondiente.

| Proyecto | Técnica | Repositorios | Aplicación |
|---|---|---|---|
| [MTG004](https://www.sarcnet.org/mtg004-high-altitude-balloon.html) | Telemetría HF de globo | WSPDCustom, Radio-Web-install | Registrar tramas de recepción con modo, UTC y señal |
| [SARC1](https://www.sarcnet.org/sarc1-high-altitude-balloon.html) | Telemetría VHF/UHF y seguimiento de campo | bricohams-sdr, Radio-Web-install | Probar decodificación con audio grabado |
| [HF Tracker](https://www.sarcnet.org/hf-tracker.html) | Baliza DDS con GNSS y control de alimentación | Fox_Hunt_Beacon, WSPDCustom | Separar sincronización, generación de señal y RF |
| [Rachel FT-817](https://www.sarcnet.org/ft-817-speech-synthesizer.html) | Lectura hablada de frecuencia, modo y señal | Radio-Web-install, antenaSatCommrotor Android | Permitir consultar el estado sin mirar la pantalla |
| [Mini Rotator Mk1](https://www.sarcnet.org/mini-satellite-antenna-rotator-mk1.html) | Rotor portátil y calibración del sensor absoluto | PortableSatLite, LibreSat | Validar rumbo en campo y separar el sensor de materiales ferromagnéticos |
| [Mini Rotator Mk2](https://www.sarcnet.org/mini-satellite-antenna-rotator-mk2.html) | Variantes de cadena y correa con carga equilibrada | antenaSatCommrotor, LibreSat | Comprobar equilibrio, recorrido y par antes de escalar |
| [SARCTRAC Mk1](https://www.sarcnet.org/sarctrac-mk1.html) | Seguimiento LEO autónomo y web local | PortableSatLite, Radio-Web-install | Mostrar estación, objetivo y estado desde el móvil |
| [SARCTRAC Mk2](https://www.sarcnet.org/sarctrac-mk2.html) | Calibración previa y arranque simplificado | antenaSatCommrotor Android, LibreSat | Dar indicaciones cuando falte la referencia de rumbo |
| [SARCTRAC Mk3](https://www.sarcnet.org/sarctrac-mk3.html) | Enlace Wi-Fi dedicado y control externo | antenaSatCommrotor, LibreSat | Probar compatibilidad con herramientas de seguimiento |
| [SARCTRAC Mk4](https://www.sarcnet.org/sarctrac-mk4.html) | Diseño para mayor carga mecánica | LibreSat, BricoHams-QO100-Station | Evaluar margen bajo carga y gestión de cable |
| [SARCTRAC Mk5](https://www.sarcnet.org/sarctrac-mk5.html) | Accionamiento de plato para espacio profundo | LibreSat, BricoHams-QO100-Station | Aplicar la metodología de apuntado a monturas compatibles |
| [SDR Receiver](https://www.sarcnet.org/sdr-receiver.html) | Demodulación, AGC, ancho de banda y cascada | bricohams-sdr, BricoHams-QO100-Station | Mostrar estado del receptor y verificar cada modo con una señal conocida |
| [SDR Transceiver](https://www.sarcnet.org/sdr-transceiver.html) | Cadena HF de RX y TX con modos digitales | WSPDCustom, Hardware-SDR | Comprobar audio y control de PTT en banco |
| [SDR Modulation Monitor](https://www.sarcnet.org/sdr-monitor.html) | Vista estrecha de espectro y cascada para observar modulación | bricohams-sdr, BricoHams-QO100-Station | Identificar datos de espectro atrasados y conservar una escala interpretable |
| [AIS Receiver](https://www.sarcnet.org/ais-receiver.html) | Recepción y decodificación SDR de AIS | bricohams-sdr | Evaluar recepción con tramas grabadas antes de habilitar servicios |
| [Portable Radio Terminal](https://www.sarcnet.org/portable-radio-terminal.html) | Estación autónoma con interfaz local y alimentación de campo | PortableSatLite, Radio-Web-install, BricoHams-Proyecto | Verificar funcionamiento sin internet y tiempo de montaje |
| [ARDF Telemetry Unit](https://www.sarcnet.org/ardf-telemetry-unit.html) | Rumbos georreferenciados con UTC y verificación de integridad | Fox_Hunt_Beacon, uv-k5-ardf-f4hwn, bricohams-web-tools | Registrar las observaciones de los cazadores y triangular |
| [APRS para HF](https://www.sarcnet.org/aprs-for-hf.html) | Posición GNSS mediante TNC e iGate | Radio-Web-install, bricohams-sdr, rt950pro-satellite-mode-aprs | Separar origen de la posición, antigüedad y recepción de la trama |
| [Radio Server](https://www.sarcnet.org/radio-server.html) | Control de radio y audio remotos | BricoHams-QO100-Station, BricoHams-Proyecto | Distinguir sesión de audio de sesión de control |
| [SARCBOT1](https://www.sarcnet.org/sarcbot1.html) | Módulos de sensores y control sobre plataforma 4WD | Fox_Hunt_Beacon, antenaSatCommrotor | Mantener sensores y actuadores comprobables por separado |
| [SARCBOT2](https://www.sarcnet.org/sarcbot2.html) | Montaje modular sobre chasis de orugas | antenaSatCommrotor | Conservar la separación física de alimentación, control y sensores |
| [USB Rig Interface](https://www.sarcnet.org/usb-rig-interface.html) | Audio USB y control de PTT | Radio-Web-install, BricoHams-Proyecto, WSPDCustom | Validar entrada, salida y liberación de PTT al desconectar |
| [Enigma](https://www.sarcnet.org/the-enigma-project.html) | Simulador previo al montaje del prototipo | exam | Referencia didáctica para simulación |
| [QSO Map](https://www.sarcnet.org/qso-map.html) | Exportación geográfica de contactos | Radio-Web-install, bricohams-web-tools | Usar archivos de exportación y evitar publicar ubicaciones por defecto |
| [CTCSS Encoder](https://www.sarcnet.org/ctcss-encoder.html) | Generación de subtón para radios VHF/UHF | bricohams-firmware, Radio-Web-install | Validar tonos y desviación con instrumentación antes de cambios de RF |
| [GPS Time Sync](https://www.sarcnet.org/gps-time-sync.html) | UTC desde GNSS cuando falta internet | Ham-Clock, PortableSatLite, WSPDCustom | Indicar procedencia y antigüedad de la hora |
| [HF Propagation](https://www.sarcnet.org/hf-propagation.html) | Variación diurna de la ionosfera | Ham-Clock, bricohams-web-tools | Presentar el contexto de propagación junto a la hora de observación |
| [Ionodata](https://www.sarcnet.org/ionodata.html) | Lectura de ionosondas para evaluar NVIS | Ham-Clock, bricohams-web-tools | Distinguir datos observados, su hora y su lugar |
| [Loop Antenna](https://www.sarcnet.org/loop-antenna.html) | Modelado y ajuste de una espira HF con VNA | condensador-mariposa-loop, Cubica-multibanda | Reutilizar el método de ajuste con la geometría propia |
| [Inverted V Antenna](https://www.sarcnet.org/inverted-v-antenna.html) | Dipolo en abanico HF de 20 y 40 m | Cubica-multibanda | Evaluar el acoplamiento entre bandas tras cada ajuste |
| [Antenna Modelling](https://www.sarcnet.org/antenna-modelling.html) | Comparación de geometrías y patrones por simulación | antena-discono, Mago-SpaceQuad, Cubica-multibanda, eggbeater-antenna, qfh-dual-band-impresa | Mantener constantes el entorno y el punto de alimentación al comparar |
| [Feed Lines and Baluns](https://www.sarcnet.org/feed-lines-and-baluns.html) | Líneas abiertas, balunes y mediciones con cargas | diplexor-2m70cm, duplexor-spacequad, Mago-SpaceQuad | Calibrar en el plano de medida y terminar puertos inactivos |
| [Zip Cord Feed Line](https://www.sarcnet.org/zip-cord-feed-line.html) | Medición de impedancia y pérdidas de un cable bifilar | condensador-mariposa-loop, diplexor-2m70cm | Medir el alimentador real antes de aplicar supuestos de simulación |
| [SARCTRAC Earth](https://www.sarcnet.org/sarctrac-earth.html) | Posición orbital, movimiento y corrección Doppler | antenaSatCommrotor, LibreSat, Radio-Web-install | Contrastar posiciones, marcos y puentes de control CAT/rotor |
| [SARCTRAC Space](https://www.sarcnet.org/sarctrac-space.html) | Apuntado y sintonía con efemérides de espacio profundo | BricoHams-QO100-Station, LibreSat | Tratar las efemérides como una fuente distinta de los TLE |
| [Deep Space Ground Station](https://www.sarcnet.org/deep-space-ground-station.html) | Plato, alimentador, LNA, filtro y SDR | BricoHams-QO100-Station, BricoHams-QO100-Remote-Listen | Validar por etapas el receptor y su referencia de frecuencia |
| [Home Automation System](https://www.sarcnet.org/home-automation-system.html) | Control y telemetría modular con Raspberry Pi y ESP | BricoHams-Proyecto | Referencia de arquitectura para servicios locales |
| [FreeDV Modem](https://www.sarcnet.org/freedv-modem.html) | Audio digital y control de radio desde un terminal | WSPDCustom, Radio-Web-install | Ensayar decodificación en RX y control CAT con radio compatible |

## Código y herramientas enlazados por SARCNET

| Proyecto de origen | Enlace público | Uso |
|---|---|---|
| AIS Receiver | [rtl-ais](https://github.com/dgiardini/rtl-ais), [RTL-SDR Blog](https://github.com/rtlsdrblog/rtl-sdr-blog) | Decodificación AIS y soporte del receptor RTL-SDR |
| ARDF Telemetry Unit | [Fldigi](https://sourceforge.net/projects/fldigi/) | Decodificación de audio BPSK31 en el puesto base |
| SARCTRAC Earth, SARCTRAC Space y FreeDV Modem | [Hamlib](https://github.com/Hamlib/Hamlib), [radios compatibles](https://github.com/Hamlib/Hamlib/wiki/Supported-Radios) | Control CAT y de rotores |
| SARCTRAC Earth y SARCTRAC Space | [com0com](https://sourceforge.net/projects/com0com/) | Puertos serie virtuales en Windows |
| Deep Space Ground Station | [Controladores Windows PlutoSDR/M2k](https://github.com/analogdevicesinc/plutosdr-m2k-drivers-win) | Soporte USB para equipos compatibles |
| FreeDV Modem | [radae_decoder](https://github.com/peterbmarks/radae_decoder) | Decodificador del proyecto enlazado |
| Mini Rotator Mk1 y Mk2 | [Formulario de Rotator7](https://www.sarcnet.org/msar-request.html) | Firmware facilitado por SARCNET previa solicitud |

El [análisis de PortableSatLite](../PortableSatLite/docs/REFERENCE-ANALYSIS.md) y la [bibliografía previa de la estación](SOURCES.md) conservan la procedencia de las referencias que ya se habían estudiado. Los modelos de antenas, esquemas y presentaciones se consultan desde las páginas originales. Las condiciones de uso se comprueban en la publicación de cada componente antes de reutilizar archivos.
