# Manual acceptance tests
1. Open Keyman Developer, create a keyboard project, import the KMN and touch layout; compile and resolve all diagnostics.
2. Create a package using the package editor, language tag alt, include compiled keyboard and documentation; build KMP.
3. Install on Android and iOS via Keyman. Enable system keyboard and test in Notes, browser, Telegram and messaging apps.
4. Type all 37 letters in both cases; verify Ј ј Ҥ ҥ Ӧ ӧ Ӱ ӱ codepoints. Test digits, punctuation, backspace, space, enter, switching layers and switching keyboards.
5. Test hardware Left and Right Alt + L/Y/J/E and Shift variants; verify ordinary Russian keys and punctuation.
6. Obtain native-speaker review of alphabet, layout and terminology. Record device, OS, Keyman version, result and issue.
7. Validate LDML against current upstream DTD/schema and add hardware form before submission. Confirm locale coverage and contributor terms.
