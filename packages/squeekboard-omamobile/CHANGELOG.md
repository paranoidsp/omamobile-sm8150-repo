# Changelog: squeekboard-omamobile

## 1.43.1-11.1 (test package, not for release)

- Corrections and suggestion taps work again in Qt apps when the text is longer than its one-line box.
- After the Hide key, tapping the same field brings the keyboard back.
- New, experimental and off: swipe typing (Settings > System > Keyboard). Slide over the letters of a word; Backspace right after takes it back.

## 1.43.1-11

- Autocorrect changes a word only when it is almost certainly a slip. Names, technical words and British spelling are left alone; other guesses are offered in the suggestion row.
- Tapping a suggestion and then Space no longer leaves two spaces, and a full stop or comma goes right after the word.
- A thumb that rolls onto the next key while pressing no longer types that one too. On Space this also put in extra spaces.
- Fast typing in Chromium and the Claude app no longer garbles the text around a correction.
- Typing long or unusual words no longer makes the keyboard lag.
- Common misspellings (recieve, seperate, teh) are always fixed.
- A word you erase and type again stays as you typed it.
- After you tap back in the text or hold BackSpace, a correction no longer touches another word.
- A space taken back with BackSpace joins the word again.

## 1.43.1-10

- Contractions: dont, im, thats and the like get their apostrophe. Where both spellings are words (its/it's, lets/let's, well/we'll ...) the next word decides, or the suggestion row offers the other one.
- A lone i becomes I, also in i'm, i'll, i've and i'd.
- Two new switches in Settings > System > Keyboard: Fix contractions, Capital I.
- Backspace right after puts back what was typed.
- A correction is no longer typed into the next text field, or lost, when the focus moves right after Space.
