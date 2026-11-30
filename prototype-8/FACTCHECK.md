# Prototype-8 fact-check — synonyms round 1

Every pair in `synonyms-round-1-script.json` was verified live
against Merriam-Webster (Thesaurus / Dictionary) on 2026-11-27
~22:18–22:20 UTC, one pair at a time, before rendering. No pair was
replaced. The rule for every question: the correct answer must be
listed as a synonym of the headword on its Merriam-Webster thesaurus
page (or, for Q7, confirmed by Merriam-Webster's own usage note),
and none of the distractors may be a synonym of the headword.

| # | Word | Correct answer | Merriam-Webster evidence (2026-11-27) | Why the distractors are wrong |
|---|---|---|---|---|
| 1 | Brave | **Courageous** | MW Thesaurus, "brave": "Courageous means having or showing an ability to meet danger or difficulty without fear... courageous indicates that fear or uncertainty has been faced and overcome." https://www.merriam-webster.com/thesaurus/brave | Cowardly = the opposite of brave (MW antonym). Afraid = the opposite of brave ("afraid" = feeling fear). |
| 2 | Happy | **Joyful** | MW Thesaurus, "happy": "Joyful implies a keen or exuberant sense of happiness." https://www.merriam-webster.com/thesaurus/happy | Angry = feeling or showing anger (opposite mood). Sad = feeling sorrow or unhappiness (opposite of happy). |
| 3 | Rapid | **Swift** | MW Thesaurus, "rapid": "rapid, swift, fast, fleet, hasty, speedy, quick, expeditious mean moving, proceeding, or acting with celerity. RAPID applies to the movement itself. SWIFT suggests great rapidity coupled with ease of movement." https://www.merriam-webster.com/thesaurus/rapid | Slow = the opposite of rapid. Late = after the expected time, not a synonym of rapid. |
| 4 | Enormous | **Huge** | MW Thesaurus, "enormous": "Huge usually suggests a size or amount that astonishes." https://www.merriam-webster.com/thesaurus/enormous | Tiny = the opposite of enormous. Average = typical or ordinary in size, not enormous. |
| 5 | Begin | **Commence** | MW Thesaurus, "begin": "begin, commence, start, initiate, inaugurate, usher in mean to take the first step in a course, process, or operation." https://www.merriam-webster.com/thesaurus/begin | End = to bring to a conclusion (antonym). Pause = to stop temporarily (antonym of begin). |
| 6 | Deceive | **Mislead** | MW Thesaurus, "deceive": "deceive implies imposing a false idea or belief that causes ignorance, bewilderment, or helplessness." "Some common synonyms of deceive are beguile, delude, and mislead." https://www.merriam-webster.com/thesaurus/deceive | Clarify = to make clear (antonym). Protect = to keep safe, not a synonym of deceive. |
| 7 | Inflammable | **Flammable** | MW, "flammable" (usage note): "The words flammable and inflammable look like opposites, but they both describe something that ignites easily and burns quickly... flammable and inflammable are synonyms. The prefix in- in inflammable is not the Latin negative prefix in-, which appears in words like inactive and intolerable, but an intensifier derived from the Latin verb inflammare, 'to inflame.'" https://www.merriam-webster.com/dictionary/flammable | Fireproof = unable to burn or resistant to burning (antonym). Non-flammable = unable to burn (antonym). |
| 8 | Wealthy | **Affluent** | MW Thesaurus, "wealthy": "wealthy, rich, opulent, affluent mean having goods, property, and money in abundance." https://www.merriam-webster.com/thesaurus/wealthy | Poor = the opposite of wealthy. Generous = willing to give or share (a trait, not a synonym of wealthy). |
| 9 | Obstinate | **Stubborn** | MW Thesaurus, "obstinate": "obstinate, dogged, stubborn, pertinacious, mulish mean fixed and unyielding in course or purpose." https://www.merriam-webster.com/thesaurus/obstinate | Flexible = willing to change (antonym). Gentle = kind and mild, not a synonym of obstinate. |
| 10 | Ephemeral | **Fleeting** | MW Thesaurus, "ephemeral": "ephemeral, evanescent, fleeting, fugitive, momentary, short-lived, transient mean lasting or staying only a short time." https://www.merriam-webster.com/thesaurus/ephemeral | Eternal = lasting forever (antonym). Solid = firm or hard, not a synonym of ephemeral. |

## Difficulty and answer positions

Difficulty rises through the round: Brave and Happy are easy openers;
Inflammable (Q7) is the common-mistake trap; Ephemeral (Q10) is the
hardest word. Correct-answer positions: B, A, B, C, A, B, A, C, B, C
(A:3, B:4, C:3, no adjacent repeats), so no positional pattern can be
learned.

## Distractor cross-check

For each question, all three options were checked against the
headword: exactly one is a synonym (the correct answer) and the other
two are either antonyms or unrelated words (see the table above). No
distractor is a near-synonym of the headword that could make the
question ambiguous.

## Overlap with the reference video

Q2 Happy→Joyful duplicates one of the @asadquize reference's 14 pairs
(the most natural easy pair). The other 9 pairs are fresh vs the
reference (Famous, Private, Explain, Fear, Way, Silence, Choose,
Happen, False, Cover, Provide, Area, Carry).

## Caption and description

Caption (171 chars, 5 hashtags): "Can you find the synonym? Ten
words — test your English vocabulary. How many can you get? Drop your
score in the comments! 🧠 #Synonyms #Vocabulary #Quiz #English
#QuizTime". The description contains no factual claim beyond the
video's own content.

## Known limits

- "Inflammable"/"inflamable" (Whisper's WER variant) is a spelling
  variant; both are pronounced /ɪnˈflæməbəl/ — see REPORT.md.
- The voiceover pronounces "Ephemeral" as in the script; the
  narration was verified by WER (0.039, all Whisper artifacts).
