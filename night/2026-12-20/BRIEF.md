# Ola Accountancy — brief for the night of Saturday 19 December 2026, publishing Sunday 20 December 2026

Renderer: `pipeline/carousel/solo.py` (repo root = /home/claude/ola-social-posts). Read its docstring.
Run it as:  cd pipeline/carousel && python3 solo.py <specs.json> <out-dir>

## FIELDS PER KIND (a missing field raises)
  tip   : id kind sizes slot hero sub cta
  acq   : id kind sizes slot hero sub cta
  edu   : id kind sizes slot hero sub cta
  joke  : id kind sizes slot setup punch hook cta
  quote : id kind sizes slot line attrib

## HARD CHARACTER LIMITS — count them IN CODE, the frame has no scrollbar
  hero <= 78 | sub <= 175 | setup <= 62 | punch <= 52 | hook <= 125 | line <= 130
`<em>…</em>` inside `hero` prints gold. Use it on a figure, on at most 4 of the 10 posts.

## CTA — exact strings, never paraphrased
  Romanian: Scrie-ne pe WhatsApp la 0330 133 1886
  English:  Message us on WhatsApp 0330 133 1886

## SLOT LABELS — these exact strings only
  RO: "Gândul zilei" | "Vino la Ola Accountancy" | "Educație financiară cu Ola Accountancy"
      | "Gluma zilei" | "Gluma serii" | "Citatul serii"
  EN: "Thought of the day" | "Come to Ola Accountancy" | "Financial education with Ola Accountancy"
      | "Joke of the day" | "Joke of the evening" | "Evening quote"
The two jokes of one day NEVER carry the same label.

## WHAT EACH SLOT IS FOR
- **Gândul zilei / Thought of the day** — a short motivational thought about business and work, or
  something Ola does well. NO figure on this slot. Do not put news on it unless you can verify it;
  you cannot search, so use the motivational or the Ola angle.
- **Vino la Ola Accountancy / Come to Ola Accountancy** — the invitation. The hero opens on what the
  reader GAINS: one fixed monthly fee, we handle the handover and write the professional clearance
  letter, the free 30 minutes, someone who actually answers. **NO penalty, fine or threat figure in
  `hero` or `punch`, ever.** A deadline may appear in the body only as reassurance ("we watch the
  dates so you do not have to"). The first consultation is FREE and lasts 30 minutes — never put a
  price on it. (The financial consultation with the CEO is £420 incl. VAT, 60 min — only mention if
  genuinely relevant.)
- **Educație financiară / Financial education** — every figure and every exclusion from the bank
  entry, written the way a good teacher explains something to someone they like. Warmth, rhythm,
  varied sentence lengths, no jargon.
- **Gluma zilei / Gluma serii** — genuinely funny, the reader recognises themselves in one beat, no
  accounting knowledge needed for the laugh. The point lands underneath in `hook`. Everyday business
  life: the bag of receipts, "I'll do it next week", the client who never pays, the phone on 30 Jan.
  A joke that needs explaining is replaced, not explained.
- **Citatul serii / Evening quote** — a REAL quotation from a named philosopher or thinker you can
  place in a named source (a book, speech, recorded interview). `attrib` is the author's name alone.
  It must speak to work, time, patience, discipline, money or building something.

## BANNED QUOTATION AUTHORS (used in the last 7 days — a writer may use NONE of these)
  Seneca, Henry David Thoreau, Julius Caesar, Confucius, Adam Smith, Lao Tzu,
  Booker T. Washington, Epictet/Epictetus, Peter Drucker
Draw from the wide pool instead: Marcus Aurelius, Aristotle, Montaigne, Pascal, Kierkegaard,
Emerson, the Dalai Lama, Marilyn Monroe, Plutarch, Cicero, Benjamin Franklin, Goethe, Victor Hugo,
Maya Angelou, Viktor Frankl, Simone Weil, Mihai Eminescu, Nicolae Iorga, Lucian Blaga, and others of
that standing. **No quotation already in `content/quotes-used.json` may be reused.** Name the source
work in the caption. If you cannot place the line in a named source, choose another.

## THE TWO WRITING RULES
1. **The first line may not lean on a name the reader does not know.** The scheme name is the answer,
   not the hook. Applies to `hero`, `punch`, `line`, the caption's opening sentence and the title.
2. **Ask for the save or the share in the CAPTION, never on the frame.** One line, immediately before
   the disclaimer, in the `ask` field. Vary the wording. SAVE when the post carries a figure or date
   the reader will need again; SHARE when it is clearly about somebody else. Never both, never a like.

## AUDIENCE AND REGISTER
Write for someone who has never heard of accounting. Name what the reader does ("ai vândut", "you
sold"). Explain or drop any term they may not know. Say what it is NOT where people get it wrong.
One idea per frame. Simple is not flat: the first line is a person talking, not a notice. Exclusions
are help, not a disclaimer. Read every line aloud as if saying it to a client across a desk.
Never put a verdict on the reader ("Not you"). Labels are parallel and neutral.

### ROMANIAN
- Address form is **"tu"**, never "dumneavoastră", never a mix. Not casual — plainly and with respect.
- Diacritics always correct (ș ț ă î â). Watch reflexive pronouns: *a obosi* takes none.
- UK schemes by their ENGLISH names: "Statutory Sick Pay", "self-employed" (never "PFA").
- Nothing blunt, nothing that talks down. A correct but harsh word is still wrong.
- Disclaimer, word for word, at the end of every Romanian caption:
  `Informații generale. Pentru situația ta, vorbește cu un contabil.`

### ENGLISH (the Ola brand's LinkedIn/Bluesky/Pinterest/Google Business set)
Written for a UK reader from the start, never translated from Romanian. Disclaimer at the end of
every English caption: `General information. For your own situation, speak to an accountant.`

## NATION
Never put the nation in the `hero`. The Ola brand reaches the whole UK: if the scheme covers the
whole UK, name no nation; if it does NOT, the nation goes in `sub`.

## WHO DOES NOT GET IT
Goes in `sub`, drawn from the bank entry's `scope.excluded`. An educational post that states an
entitlement without its exclusion does not ship.

## HARD BOUNDARY
No immigration or residency advice of any kind. No guarantees, no "chartered", no tax-avoidance
suggestion, no invented statistic, testimonial or client story.

## SEASON — tomorrow is Sunday 20 December 2026
Five days to Christmas. The quiet week before the holidays; many firms wind down. Underneath it:
Self Assessment on 31 January, five and a half weeks away, and January VAT quarter. A seasonal joke
must tie the occasion to a real accounting point, not put a hat on the logo.

## DELIVERABLES
Write to `night/2026-12-20/` in the repo:
  - `<set>.json`      — the JSON array of post dicts, in the exact shape solo.py requires
  - `<set>-captions.json` — object keyed by post id, each `{"caption": ..., "ask": ..., "title": ...}`
`caption` is the body WITHOUT the ask and WITHOUT the disclaimer (the scheduler joins them).
`title` is the short headline used for the TikTok title and the Pinterest pin title (<= 95 chars).
Then render into `posts/2026-12-20/` and OPEN at least four rendered PNGs and look at them.
Do NOT push and do NOT schedule.
