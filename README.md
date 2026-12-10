# JARVIS ULTRON — Android

APK de `ultron.py` con Kivy. `ultron.py` va intacto; `android_shim.py`
sustituye Windows/WSL por shell de Android y puente Java.

## Compilar en local (WSL2 + Docker)

    sudo apt update && sudo apt install -y docker.io
    sudo usermod -aG docker $USER && newgrp docker
    docker run --rm -v "$PWD":/home/user/hostcwd \
      -v "$HOME/.buildozer":/home/user/.buildozer \
      kivy/buildozer -v android debug

APK en `bin/`. Primera vez: ~3 GB de SDK/NDK, 20-40 min.

## Compilar en GitHub

Push a `main` -> Actions compila -> artifact `ultron-apk`.
`git tag v1.0 && git push --tags` -> release con el APK adjunto.

## Instalar

    adb devices
    adb install -r bin/*.apk

O copia el APK al movil y abrelo (permite origenes desconocidos).

## Permisos que hay que conceder a mano

- "Acceso a todos los archivos" (descargas, QR, backup).
- "Modificar ajustes del sistema" (brillo).

## Limitaciones reales

- Sin WSL ni PowerShell: no hay nmap, hydra, sqlmap, git ni compilaciones.
- El catalogo de herramientas funciona en el PC, no aqui.
- El motor LLM necesita clave externa: boton CLAVES.
- Sin Ollama local, sin pyautogui, sin OpenSCAD.
- SI funcionan: SQLite, GitHub API, mempool, CoinGecko, SEPA, QR, carteras,
  caza de brainwallets, banco, cobros, voz, portapapeles, volumen, brillo.
