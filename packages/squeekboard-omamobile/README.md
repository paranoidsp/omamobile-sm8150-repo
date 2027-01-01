# squeekboard-omamobile

squeekboard 1.43.1 with autocorrect and a three-word suggestion strip above the
keys, keeping squeekboard's look. Replaces (`provides`/`conflicts`) the stock
`squeekboard`; the omamobile layouts (`omamobile-shell`) work unchanged.

- Space or `. , ! ? ; :` replaces an unknown word with the closest common one
  (QWERTY neighbours, doubled letters, swapped letters and missing apostrophes
  are cheap; frequency breaks ties). Backspace right after undoes it and adds
  the word to `~/.local/share/squeekboard/personal-words.txt`.
- Contractions: `dont`, `im`, `thats` ... are corrected. Where both spellings are
  words (`its`, `lets`, `well`, `were`, `ill`, `id` ...) the strip offers the other
  one, and Space after the next word corrects clear pairs (`its a`, `so well see`).
  A lone `i` becomes `I`. Backspace right after restores the text and leaves the
  word alone in that field (it is not learned).
- Changes a word only when it is almost surely a slip: short words need a letter swap or a tap near the edge of
  the key; anything less sure is only offered in the strip. About 190 common misspellings are always fixed.
- Never corrected: known words (also names, slang and British spelling, `data/words/seen.txt` and `extra.txt`), ALL CAPS, camelCase, tokens with digits or
  `. / @ _ : -`, a word already earlier in the text, and password, PIN, number,
  phone and email fields (no strip there either).
- In a terminal only at an agent's prompt (Claude Code), and in an address bar only once a Space makes it a search
  (`sentences-everywhere`, `src/front.rs`). Which program is in front comes from Hyprland (the window's process) and
  `/proc` (the terminal's foreground group), inside tmux also from tmux; the screen is never read, and anything
  unclear counts as "as typed". A new agent goes into `AGENTS` there, once its prompt takes DELs and letters in one piece.
- Strip: middle = what Space commits (bold when it is a correction), left = the
  word as typed in quotes (tap keeps it and learns it), right = a completion.
- `hold-ms` (420; 150 to 1000): how long a letter or the full stop is held for its symbol.
- Settings: `gsettings set sm.puri.Squeekboard autocorrect false`,
  `... suggestions false` (strip; takes effect on restart).
  `... contractions false`, `... capitalize-i false` (works with autocorrect off).
  `SQUEEKBOARD_NO_AUTOCORRECT=1` turns all of it off.

Patches are `git format-patch v1.43.1..kilo/contractions` of the source; 0018 is `git diff` from there to `bilbo/fewer-corrections`
tree; regenerate them there, not by hand. Word list: `tools/gen-lexicon.py`
(in patch 0003).

## Data

Word pairs (which word follows which) are counted from the English sentences of [Tatoeba](https://tatoeba.org), by its contributors, [CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/).
