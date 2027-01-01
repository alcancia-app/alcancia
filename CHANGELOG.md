# Cambios · Changelog

Lo que cambia para quien usa Alcancía, en palabras simples. Cada versión, con su descarga y su huella SHA-256, está en
[Releases](https://github.com/alcancia-app/alcancia/releases).
*What changes for people using Alcancía, in plain words. Every version, with its download and SHA-256 checksum, is in Releases.*

## Sin publicar · Unreleased

- Ejemplo nuevo para exportar un mes a una planilla local con categorías, totales por moneda y presupuestos, sin cambiar los datos de Alcancía. · *New example to export a month to a local spreadsheet with categories, per-currency totals and budgets, without changing Alcancía data.*

## 0.3.0 · 2026-11-09
- Alcancía tiene el estilo nuevo de la familia: en el computador, barra lateral oscura y fondo cálido. En el celular, la barra de abajo queda igual. · *Alcancía has the family's new look: on the computer, a dark sidebar and a warm background. On the phone, the bottom bar stays the same.*

## 0.2.0 · 2026-11-08

- La app de Mac es más liviana: ahora está hecha con Rust y Tauri, sobre el navegador del sistema. Tus datos, tus cuentas
  conectadas, la copia para el celular y tus ajustes siguen igual. Al tocar un aviso de pagos, la app se abre, pero por ahora no
  salta sola a Pagos.
  *The Mac app is lighter: it's now built with Rust and Tauri, on the system's browser. Your data, connected accounts, the copy for
  your phone and your settings stay the same. Tapping a payment reminder opens the app, but for now it doesn't jump to Payments.*

## 0.1.0 · 2026-11-02

- **Primera versión para descargar:** Alcancía para Mac (macOS 15, Apple Silicon) ya se baja desde
  [Releases](https://github.com/alcancia-app/alcancia/releases/latest), sin compilar nada. La app no está firmada por Apple: la
  primera vez, ábrela desde Ajustes del Sistema → Privacidad y seguridad → «Abrir igualmente». Las versiones siguientes te llegan
  dentro de la app.
  *First downloadable version: Alcancía for Mac (macOS 15, Apple Silicon) can now be downloaded from Releases, nothing to build. The
  app isn't signed by Apple: the first time, open it from System Settings → Privacy & Security → “Open Anyway”. Later versions reach
  you inside the app.*
- Con años de movimientos, el Inicio, Pagos y Presupuesto responden unas 3 veces más rápido cada vez que tocas algo.
  *With years of transactions, Home, Payments and Budget respond about 3 times faster every time you tap something.*
- En la primera pantalla también eliges el idioma con las teclas 1 y 2 (o las flechas), y cada idioma muestra su número.
  *On the first screen you can also pick the language with the 1 and 2 keys (or the arrow keys), and each language shows its number.*
- La app de Mac ahora usa la base común de Pieza: si algo se queda pegado (una cartola enorme, tu IA que no responde), Alcancía lo
  detiene y te lo dice en vez de quedar esperando para siempre, y al cerrarla no queda nada corriendo por detrás. Las actualizaciones
  esperan a que termine lo que está haciendo, y el menú suma Ayuda con el sitio y el código. Tus datos, tus conexiones, tu copia para
  el celular y tus ajustes siguen igual: no tienes que hacer nada.
  *The Mac app now runs on Pieza's shared base: if something gets stuck (a huge statement, an AI that doesn't answer), Alcancía stops
  it and tells you instead of waiting forever, and nothing keeps running in the background after you quit. Updates wait until it
  finishes what it's doing, and the menu gains Help with the website and the code. Your data, connections, phone copy and settings
  stay the same: you don't need to do anything.*
- Si tu IA está desactualizada, el aviso ahora te dice dónde elegir otra (Ajustes → Tu IA). Al escribir en un campo mientras
  Alcancía se pone al día, el cursor queda donde estaba.
  *If your AI is out of date, the notice now tells you where to pick another one (Settings → Your AI). When you type in a field
  while Alcancía refreshes, the cursor stays where it was.*
- Los errores de las conexiones (por ejemplo «Mercado Pago no aceptó la llave») ahora salen en tu idioma, y una respuesta enorme o
  que tarda demasiado se corta en vez de dejar la revisión colgada. Tu copia para el celular y tu frase siguen sirviendo igual.
  *Connection errors (for example «Mercado Pago didn't accept the key») now show in your language, and a huge or very slow answer
  is cut off instead of leaving the check hanging. Your phone copy and your passphrase keep working the same.*
- Antes de borrar un pago que se repite (o de desconectar el celular), Alcancía te pregunta, con «Cancelar» ya elegido: un Enter
  apurado no borra nada. Lo mismo al borrar la conversación con Alcancía.
  *Before deleting a recurring payment (or disconnecting your phone), Alcancía asks you, with «Cancel» already selected: a hurried
  Enter deletes nothing. The same when you delete your conversation with Alcancía.*
- **Apariencia:** en Ajustes eliges si Alcancía se ve clara, oscura o como el sistema (también en el celular).
  *Appearance: in Settings you choose whether Alcancía looks light, dark or matches your system (on your phone too).*
- Los diálogos se manejan mejor con el teclado: el foco queda adentro, Esc o tocar fuera los cierra y vuelves a donde estabas.
  Los avisos ya no se pisan: salen uno después del otro. Al actualizar ves el paso y una barra de avance, y en Ajustes puedes
  enviarnos un comentario o una idea (se abre GitHub con tu mensaje listo; nada tuyo se incluye).
  *Dialogs work better with the keyboard: focus stays inside, Esc or tapping outside closes them and you're back where you were.
  Notices no longer overwrite each other: they show one after another. While updating you see the step and a progress bar, and in
  Settings you can send us feedback or an idea (GitHub opens with your message ready; nothing of yours is included).*
- **Por dentro, piezas de Pieza:** tu IA, los ajustes y los idiomas ahora usan las piezas compartidas de la familia (`nucleo`, `ia`,
  `i18n`). Probar tu IA en Ajustes usa las mismas protecciones que todo lo demás (sin herramientas, sin tu memoria) y, si tu IA es
  muy antigua para correr con ellas, Alcancía te pide actualizarla en vez de usarla sin protección. Tus datos siguen en `~/Alcancia`.
  *Under the hood, Pieza pieces: your AI, settings and languages now use the family's shared pieces (`nucleo`, `ia`, `i18n`).
  Testing your AI in Settings uses the same protections as everything else (no tools, no memory) and, if your AI is too old to run
  with them, Alcancía asks you to update it instead of using it unprotected. Your data stays in `~/Alcancia`.*
- Tu IA ya no usa tu memoria de Claude ni tus extensiones al ayudarte con tus finanzas: solo ve lo que Alcancía le muestra.
  *Your AI no longer uses your Claude memory or extensions when helping with your finances: it only sees what Alcancía shows it.*
- Los nombres de pagos, cuentas y movimientos se muestran siempre como texto, nunca como parte de la página.
  *Payment, account and transaction names are always shown as plain text, never as part of the page.*
- Alcancía se abre y se actualiza unas 4 veces más rápido cuando tienes años de movimientos.
  *Alcancía opens and refreshes about 4 times faster when you have years of transactions.*
