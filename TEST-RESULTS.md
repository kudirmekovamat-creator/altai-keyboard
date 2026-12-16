# Test results — 2026-12-16

User-reported manual tests, not independent runtime certification.

- Android 1.0.3: 14/14 checks passed (upgrade, duplicate check, letters, Shift, Caps Lock, long press, punctuation, switching, appearance, stability).
- Android 1.0.4: 10/10 targeted checks passed (single Shift, automatic return, second tap after 1 and 10 seconds, quick double tap, persistent uppercase, extra letters, third tap, repeated cycle, appearance). Full regression suite not repeated.
- Windows 1.0.4: 7/10 initially confirmed. Caps Lock malfunctioned; after reboot user reported all functions working, including the requested follow-up checks. Root cause unknown.
- Right Alt not separately verified on hardware. iOS, macOS, Linux and Web not tested.
- GitHub v1.0.4: 10/10 acceptance checks passed on Windows and Android.
- Local v1.0.5: Android 10/10 targeted checks passed, including all six long-press cases, case transitions and Shift cycle. Windows 11/11 passed, including reboot confirmation.
- GitHub v1.0.5 build and acceptance tests pending.
