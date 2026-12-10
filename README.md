# Dida AI Video — prototype 0.1
Upload all files (including hidden .github directory) to GitHub. Open Actions > Build APK > latest run > Artifacts > DidaAI-APK. Extract APK and install. Build not tested locally.

Backend: on a GPU machine install backend/requirements.txt, set DIDA_TOKEN to a strong random secret, then run `uvicorn server:app --host 127.0.0.1 --port 8000` from backend. Expose through an authenticated HTTPS reverse proxy that forwards Authorization and allows long requests. Enter HTTPS base URL and token in Android. Never commit tokens. A Colab GPU may be used for experiments subject to Colab restrictions; persistent API hosting is not guaranteed or recommended on free Colab.

Current backend supports Wan 2.1 text-to-video only, 49 frames at 16 fps, no audio. Image selection is UI scaffolding; backend rejects image requests. LTX, image generation, Arabic localization and production reliability are not implemented. GPU generation and APK build have not been tested. No bundled model weights.
