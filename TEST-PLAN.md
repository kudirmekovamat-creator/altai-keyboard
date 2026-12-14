# Manual acceptance tests
1. Open Keyman Developer, create a keyboard project, import the KMN and touch layout; compile and resolve all diagnostics.
2. Create a package using the package editor, language tag alt, include compiled keyboard and documentation; build KMP.
3. Install on Android and iOS via Keyman. Enable system keyboard and test in Notes, browser, Telegram and messaging apps.
4. Type all 37 letters in both cases; verify Ј ј Ҥ ҥ Ӧ ӧ Ӱ ӱ codepoints. Test digits, punctuation, backspace, space, enter, switching layers and switching keyboards.
5. Test hardware Left and Right Alt + L/Y/J/E and Shift variants; verify ordinary Russian keys and punctuation.
6. Obtain native-speaker review of alphabet, layout and terminology. Record device, OS, Keyman version, result and issue.
7. Validate LDML against current upstream DTD/schema and add hardware form before submission. Confirm locale coverage and contributor terms.

Windows v0.8 user report: letters, left Alt, left Alt+Shift, Notepad, Word, Excel, Edge and Yandex (after restart) passed. Right Alt unavailable. Shift digit punctuation failed. Retest v0.9; verify KMP installation and Android/iOS. Start Keyman before applications; restart browser if needed.

Windows v0.9: all 14 planned user tests passed; additional Caps Lock + Alt case issue reported. v0.9.1: test Alt and Alt+Shift with Caps Lock on and off for all four letters, ordinary letters with Caps Lock, punctuation and application regression. Right Alt remains untested.

## v0.9.2
Test Android: five rows, all 37 letters both cases, long press Е/Ё and Ь/Ъ, digits in both layers, punctuation, Shift, delete, space, Enter, language switch, numeric layer, equal letter widths, comfort. Windows regression and upgrade without duplicate.
