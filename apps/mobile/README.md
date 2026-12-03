# Scam Shield — Mobile App (Flutter)

Owner: Member 4 (App, Bot & Integration)

The Android app is built with Flutter. This directory is a placeholder until
`flutter create` is run to initialise the project.

## Status

Flutter project skeleton is not yet created. The backend API and core ML
pipeline will be scaffolded first (Month 1–2), then the app will be wired up
in Month 2–3.

## Planned Screens

| Screen           | Description                                              |
|------------------|----------------------------------------------------------|
| Home             | Input selector: paste text, share URL, upload image/audio |
| Result           | Verdict card with risk score, scam type, explanation     |
| Report           | One-tap buttons for Chakshu, 1930, cybercrime.gov.in     |
| History          | Local history of past checks (device-only, no cloud sync)|
| Settings         | Language preference, notification toggle                 |

## Setup (once Flutter is initialised)

```bash
cd apps/mobile
flutter pub get
flutter run
```

## Notes

- Target platform: Android (iOS is out of scope for this project).
- Minimum SDK: Android API 21 (Android 5.0).
- State management: TBD (Provider / Riverpod / BLoC).
- API communication: `http` or `dio` package → `services/api` at port 8000.
- Build artefacts (`build/`, `.dart_tool/`) are git-ignored.
