# Changelog: squeekboard-omamobile

## 1.43.1-44.109

- The package holds the texts of its licences: the keyboard's own and those of its word lists. Nothing else changed.

## 1.43.1-44.108

- Settings > Keyboard > Hold a key for its symbol after: choose 0.2, 0.25, 0.3, 0.35 or 0.42 seconds (0.42 as before).
  It counts for letters, for the extra keys of the terminal and for the full stop's signs, at once. The menu of a held
  comma, the long Backspace and holding a suggestion take as long as they did. Needs omamobile-settings 0.2.0-95 or
  newer for the box to try it in.
- A letter you rest on longer than that gives its signs, also with swipe typing on: start the slide sooner.

## 1.43.1-44.106

- A few entries of the word list changed. Names and words the keyboard learned from you are kept.

## 1.43.1-44.105

- In ordinary text boxes nothing is different from before 44.104. There, the "i" before a quick Enter and the capital at
  the start of a box opened from the terminal could go wrong.

## 1.43.1-44.104

- In the terminal, what you type at Claude Code's prompt is corrected as in a message: typing slips, capitals, don't and
  I. Backspace right after takes it back. The shell, vim, ssh and every other program get what you type, and so do
  lines that begin with / ! or #, and paths, file names, options and anything with a digit.
- In the address bar, a search is corrected too: from the first space on. A single word and every address stay as typed.
- Settings > Keyboard > Correct in the terminal and address bar turns both off.
- Known limits: only in the terminal foot, also inside tmux. In Claude Code's vim mode the letters of commands count
  as text: turn the switch off there. The first word after you empty the prompt with a long Backspace is not corrected.

## 1.43.1-44.103

- More words and names are known, so they are left as typed.

## 1.43.1-44.102

- The ?123 keys have Esc at the top left, where the letters have Mic (to leave a full screen, close a menu).

## 1.43.1-44.101

- No empty suggestion bar above the keys on the lock screen and in password prompts.
- If the cursor jumps to another box while BackSpace is held, the deleting stops there. Rarely one letter still goes
  before the keyboard hears of the jump.

## 1.43.1-44.100

- A tap that lands a little above a top-row letter now types the letter. Before, it could start voice typing or
  switch to the one-row keyboard.

## 1.43.1-44

- When a page hangs for a moment after Space and you tap another box, the correction no longer lands there (it could
  delete that box's letters). The price: on a page slower than a tenth of a second, the word stays as typed.

## 1.43.1-43

- A small "i" before Enter or before a full stop now becomes "I" in web pages and web apps too.
  Known limit: in such a page, text written into the box by a program that does not say so, in the instant between the "i"
  and Enter, can cost the last letter of that text. Voice typing and pasting say so and are safe.

## 1.43.1-42

- Sliding left from Backspace over words: now and then, in web pages, the words stayed. Now they go.

## 1.43.1-41

- In some apps, with Swipe to type on, a sign from a held letter came only every other time when one followed another. Now every one comes.

## 1.43.1-40

- A letter typed right after Enter gets its capital in web pages and apps built on them. Before, it stayed small unless you waited a moment.
- More typing slips are mended, and code, commands and British spellings are left alone.

## 1.43.1-39

- Swipe typing works in the terminal too, when Swipe to type is on. The next word gets its space by itself, and Backspace right after a swipe takes the whole word back. Tapping, held signs, Esc, Tab, Ctrl and Alt are as before.
- With swiping on, a letter in the terminal repeats when you slide up from it and rest there for a moment. With swiping off it repeats at once, as before.
- The key Mini above the letters changes to a small keyboard: one low row with a large Mic key, Backspace, space and Enter, in the terminal also Esc and ^C. The key at its left end brings all keys back. The choice is remembered. Password, PIN and number fields always get the full keyboard.
- The large Mic key says "Wait" until voice typing really listens, then "Listening". "Voice is off" means that nothing came of the press.
- Everything new in 1.43.1-38.1 is here.

## 1.43.1-38

- Voice typing and pasting tell the keyboard, and it corrects nothing until a second after. Before, a correction made at that moment could take a letter of the text that came in. A paste from a web page's own menu is not covered yet.
- Pressing a key vibrates on a signal of its own, apart from the rest of the phone.
- There is no -36 and no -37.

## 1.43.1-35

- After the phone was turned on its side and back, the keyboard could stay as low as it is on its side, and the height chosen did nothing. It now follows the way the screen is up.

## 1.43.1-34

- Words with a letter left out are corrected far more often: "becuse", "shoud", "adress".
- The words offered next look at the last two words, not only one, and fit more often.
- In apps, a lone "i" also becomes "I" before Enter, and before a full stop after words like "do" and "than". "i.e." stays as it is. Web pages are as before: there an "i" before Enter or a full stop stays small.
- Settings > System > Keyboard > Version and changes shows which keyboard is on the phone and what each version changed (with omamobile-settings 0.2.0-59).

## 1.43.1-31

In the terminal:

- The row above the letters is new: a large Esc at the edge, Tab, Ctrl, Alt, : / { | and up and down. Slide sideways from a key for more: : has $ * % ^, / has ? \ ~ `, { has } [ ], | has = < >, Tab has Shift+Tab, Ctrl has ^C ^R ^D ^U ^W ^Z. The small keys beside a and l are " and -.
- Left and right: slide on the space bar. With that switched off in Settings they are behind Shift, on the page >_.
- Ctrl and Alt are for the next key and then go off. Two quick taps keep them on, shown by a line under the name; another tap ends it. They also go off when you change to another window.
- Holding a letter for its sign now types only the sign. Before, the letter came first and was taken back, which vim took for commands: holding d for $ deleted a letter.
- To repeat a letter (h j k l x w b in vim), press it, slide up and stay there. It stops by itself after 100 times, letters that do not move the cursor after 40.

## 1.43.1-29

- The bottom row is the same in every text field: ?123, one key, space, full stop, Enter. The one key is the comma, / where a web address goes, @ where an e-mail address goes. Hold it for the settings. The / between space and full stop is gone.
- Web addresses, e-mail addresses and the terminal have the same pages of signs and the same signs on held letters as everywhere else.
- Terminal: Esc, Tab, Ctrl, Alt, |, ~, / and the arrows stay on top. The function keys (>_) are now in the top row behind Shift.

## 1.43.1-28

- Words from the last text no longer stay above the keys on the lock screen or in a password field. They go as soon as you leave the text.
- Held letters give their signs in the same places as Android's keyboard: @ # $ _ & - + ( ) on the second row, * " ' : ; ! ? on the third. The other signs and accents come when you slide.
- The pages ?123, =\< and 1234 have their keys where Android has them. A sign held there offers its relatives: $ has the rupee, euro, pound, cent and yen. Let go without sliding and it stays as it is.
- The globe key is gone from these pages. To change the language, hold the comma and open Settings.
- One Backspace after an "I" no longer keeps every later "i" in that text box small.
- After two fingers had touched the keyboard and an app together, a letter could turn into its symbol by itself, or a full stop get lost. Fixed.
- Autocorrect leaves names of people and programs alone, changes nothing into a rude word, and the bar offers more of what may have been meant.

## 1.43.1-27

- A word above the keys needed two taps, and the key after it was lost, from the moment two fingers had touched the keyboard and an app together until the keyboard was restarted. Every tap now counts where the finger is.
- A word you swiped or picked above the keys is never changed by the space or full stop after it.
- Autocorrect mends many more slips: a neighbouring key also when it was hit in the middle, a missing or extra letter, a lost space. It knows 37,000 more rare words, so it leaves those alone. Backspace right after a correction brings your word back.

## 1.43.1-26

- The words above the keys and the menu of the comma key could stop reacting to taps until the keyboard was restarted, while the letters went on working. They now react to any finger.
- While you swipe a word, a line in the theme's colour follows your finger.
- "i" and "im" typed just before a swiped word become "I" and "I'm".

## 1.43.1-25

- A tap just after the "Never show" question went away no longer types the suggestion that took its place.
- An app can ask for no automatic capital; Settings does so where you write what a short form stands for (with omamobile-settings 0.2.0-50).

## 1.43.1-24

- Your own short forms: "omw" and a space becomes "On my way", if you set it so in Settings > System > Keyboard > Short forms and hidden words. Backspace right after gives the short form back. In a mail address box the keyboard offers it above the keys and waits for your tap. Never in password fields.
- Hold a suggestion and tap "Never show": it is not offered, put in by autocorrect or swiped again. Settings shows the list and can bring a word back.
- A word the keyboard learned from you can be forgotten: hold it above the keys and tap "Forget".
- Both lists stay on the phone. "Forget what was learned" leaves them alone.

## 1.43.1-23

- Slide left from Backspace to delete whole words. The row above the keys shows what will go; slide back to take less, lift to delete.
- Undo above the keys after Backspace took more than a few letters. It goes away with the next key, or after half a minute.
- Hold the full stop for ? and slide for ! ' - : and ". In web and mail address fields it offers .com, .org, .in and .net.
- The button for copied text no longer shows the text, which could be a password. A web address shows its site.

## 1.43.1-22

- Hold a letter and slide to an accent or another sign. The number or symbol in the corner still comes first: hold and let go. This also works while swiping is on.
- After you copy a line of text, the row above the keys offers it for three minutes; a tap types it. Never something a password manager copied, never in password fields or on the lock screen, and it is not stored. Off in Settings > System > Keyboard.
- The keyboard asks apps for the cursor less often when you aren't typing.
- Known: in GTK 3 apps a tap on a suggestion while text is selected can still delete text.

## 1.43.1-21

- Tap a word you wrote and the row above the keys offers what it was meant to be; a tap there replaces the whole word. Not in GTK 3 apps, which don't tell the keyboard about the tap.
- While text is selected the row above the keys stays empty. Before, a tap there could delete words next to the selection.

## 1.43.1-19

- Hold the comma key for a small menu: the size of the keys, one-handed left or right, the row of digits, swiping, and the keyboard's settings. A short tap still types a comma. In password fields and on the lock screen holding it does nothing.
- A fourth size, extra tall. A new size or the row of digits shows at once.

## 1.43.1-17

- Swipe from letter to letter to type a word (off until you turn it on).
- Hold a letter for the number or symbol in its corner. The letter shows above your finger while a key is down, never in password fields.
- The row above the keys offers an emoji for words such as pizza, and the sign-in code from an SMS that just came in.
- A row of digits, lower or taller keys, and a one-handed keyboard on the left or right.
- A tap between two keys types the letter the word goes on with.
- Each has a switch in Settings > System > Keyboard.

## 1.43.1-15

- Autocorrect also looks at the word before. The row above the keys offers the next word. A word of yours that you typed three times is remembered, on the phone only. Two spaces make a full stop, sliding on the space bar moves the cursor, Backspace held down deletes whole words. The keyboard comes back when you tap the same field after Hide. Each has a switch in Settings > System > Keyboard, and learned words can be deleted there. Word pairs come from Tatoeba (CC BY 2.0 FR).
- A corrected word can no longer land in another text field when you move on quickly. If the app is too slow to show where you are, the word stays as you typed it.
- Backspace held down stops when its text field or the keyboard goes away.

## 1.43.1-12

- A correction no longer adds or removes letters when the app is slow to say what is in its text field ("wierdweird", "iI", a lost next word). If the app answers too late, the word stays as you typed it.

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
