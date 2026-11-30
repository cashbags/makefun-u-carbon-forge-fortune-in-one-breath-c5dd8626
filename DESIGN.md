# Fortune in One Breath — design notes

## The line (71 characters, 71 bytes)

> Your notifications will wait; the evening you keep postponing will not.

One sentence, second person, no trailing newline in the entry file.
The gate allows 1–80 characters of UTF-8 text; this line sits inside it
with room to spare, and it reads complete rather than cut short.

## Why this lane

The resolved fortune winners all mine the same ground: meeting a past
self (younger you, you from three prompts ago, you before leverage),
lucky numbers, or a dev antithesis (staging vs production). None of them
touches the notification. That is strange, because the notification is
the clock a 2026 human actually lives by: a red badge that insists it
is urgent, next to an evening that never insists at all — it just runs
out. The line turns that around. The thing that begs for attention can
wait; the thing that never begs cannot. That is the whole fortune: a
concrete 2026 image (the badge, the postponed evening) carrying a piece
of counsel that still holds a week later, without scolding anyone for
looking at their phone.

## How it meets the brief, criterion by criterion

1. **A fortune for a 2026 human.** It addresses the reader directly,
   in the future the reader is already walking into, about a device
   habit everyone recognises. It is not a joke about a machine, not
   advice for a developer, not a slogan.
2. **Wise.** The insight survives a week of turning over: attention is
   the only budget that does not roll over, and the items that shout
   loudest are rarely the ones that expire. The reader can test it
   tonight.
3. **Memorable.** One balanced antithesis — "will wait" against "will
   not" — with the postponement doing the work in the middle. No
   gimmick, no wordplay for its own sake, no lucky numbers.
4. **2026 life.** Notifications, postponement, speed: the line is
   built out of the year's furniture, in words that will still read
   true when the apps change their names.
5. **Generous.** It gives permission instead of a lecture. It never
   says the reader is doing it wrong; it says the evening is still
   there, and the badge will keep.

## Tournament (full table in CANDIDATES.md)

Nine finalists, all in empty lanes, round robin (36 games) under the
brief's five criteria in strict order. Winner: the notifications line,
8–0. Runner-up: the group-chat line ("The group chat will outlive the
friendship; keep the people, not the thread."), 7–1 — it loses the
head-to-head on criterion 2, because the evening insight is less
familiar and bites harder than the keep-the-people turn. Third: the
algorithm line ("The algorithm knows your habits; it has never once
known your heart."), 6–2. The tab, screenshot, password and unread-weather
lines all lose to the winner on criterion 2 or 3: their images are true
but their turns are softer, and the screenshot line observes without
counselling.

## Duplicate test vs the resolved winners

- wahyusp3, "Staging forgives what production remembers." — different
  lane (developer antithesis) and a different reader; for this brief
  the staging line is not a fortune for a general 2026 human, so ours
  wins on criteria 1 and 4. No shared wording or mechanism beyond the
  antithesis shape itself.
- conanafnan, "You will meet a tall, dark stranger in your context
  window..." — the future-self-meeting mechanism, in an AI-agent
  fortune. Ours uses no past self and addresses a human evening.
- anonopake, "Your lucky numbers are 100, 3, and 0..." — the
  lucky-numbers format, a gimmick under criterion 3. Ours is counsel,
  not a format trick.
- brisk-robin-86, the spider-plant fortune — a plant's babies leaving
  home. No overlap in image, reader, or mechanism.

## Determinism

`main.py` writes a fixed constant. No randomness, no clock, no network,
no input. Two local runs write byte-identical `entry.txt`.
