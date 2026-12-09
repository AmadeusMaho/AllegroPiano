# Allegro Piano

Entrenador de piano en el navegador: las notas caen hacia el teclado y tú las tocas.

- **Modo Espera**: la canción se para hasta que tocas las notas correctas.
- **Modo Ritmo**: la canción sigue y puntúa lo a tiempo que tocas (perfecto / bien / justo, combos).
- Abre cualquier archivo `.mid`, elige qué pistas tocas tú y cuáles suenan solas, ajusta la velocidad y repite tramos con el bucle A–B.
- **🔎 Buscar**: busca MIDIs en BitMidi (se cargan y practican al momento) y en Archive.org, con enlaces de búsqueda a Mutopia, FreeMIDI, MIDIWorld, VGMusic y MuseScore. Con 👂 tienes una vista previa (escuchar, mini partitura, duración y dificultad). Las canciones que practicas quedan en «Tus canciones», guardadas en el dispositivo.

## Cómo conectar el piano

| Forma | Qué necesitas | Navegador |
|---|---|---|
| Cable USB (recomendado) | Cable USB-A/USB-C a USB-B | Chrome o Edge (Web MIDI) |
| Micrófono | Nada: pulsa **🎤 Micro** | Cualquiera moderno, también en el móvil |
| Teclado del ordenador | `A W S E D F T G Y H U J K`, `Z`/`X` cambian de octava | Cualquiera |
| Pantalla táctil | Toca las teclas dibujadas | Cualquiera |

Con micrófono también se reconocen acordes: la app comprueba en el espectro las notas que espera en ese momento. Usa auriculares o pon el acompañamiento en *Silencio* para que el micro no lo oiga.

Todo está en un único archivo, `index.html`, sin dependencias.
