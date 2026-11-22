# PUBLISHING CONFIG — final recommendation (12-hour rain video)

Research date 2026-11-22. Sources linked inline. Items marked **judgment** are my
recommendation, not a statement from YouTube.

## 1. The config, all in one place

| Item | Final choice |
|---|---|
| Channel display name | **Ambient Rain** |
| Channel handle | **`@ambientrainforest`** — checked free on 2026-11-22 (`@AmbientRain`, `@ambientrainsounds`, `@raininforest` are all taken) |
| Video title | **`Rain Sounds for Sleep — 12 Hours Rain & Thunder (No Music)`** |
| Alternate for A/B test | `12 Hours of Rain & Thunder for Sleep \| Forest Rain, No Music` |
| Thumbnail | `assets/thumbnail_12h.jpg` — real drone frame, big "12 HOURS", small "RAIN & THUNDER · NO MUSIC" |
| Tags | `rain sounds, rain sounds for sleep, rain and thunder, sleep sounds, forest rain, rain no music, rain ambience` |
| Category | Music (id `10`) |
| Language | English |
| License | Standard YouTube License |
| Audience | **No, it's not made for kids** |
| Privacy | Upload **private** → review in Studio → publish |
| Playlist | **Rain for Sleep — Long Ambience** |
| Hashtags | `#RainSounds #SleepSounds #RainAndThunder` (3, at end of description) |
| End screen | Subscribe + playlist, last 5–20 s |
| Pinned comment | "Sleep well. More long rain videos in the playlist." |
| Embedding / comments | on |

## 2. Why this title

YouTube's own [title guidance](https://support.google.com/youtube/answer/12340300):
accurate, succinct, most important words first, limit ALL CAPS/emoji, choose a
*searchable* or *intriguing* title deliberately.

Search results I pulled for this exact niche (views at check time):

| Title | Runtime | Views |
|---|---|---|
| 10 Hrs (NO ADS) of Light Rain and Thunder with Black Screen | 10h | 8.5M |
| 10 Hours Rain & Thunder \| Rainstorm Sounds for Sleep, Studying or Relaxation | 10h | 21.4M |
| Rain Sound On Window with Thunder Sounds… for Sleep, Study and Relaxation, Meditation | 8h | 142.9M |
| THUNDER and RAIN Sounds for Sleeping BLACK SCREEN | 10h | 222.5M |
| 3 Hours of Gentle Night Rain, Rain Sounds for Sleeping… | 3h | 252.8M |
| Rainstorm Sounds for Relaxing, Focus or Deep Sleep \| 8 Hour Video | 8h | 114.5M |

The recurring elements are: **the main search phrase**, **an honest duration**,
**use cases**, and a **differentiator** ("no music", "no ads", "black screen").
Our title front-loads `Rain Sounds for Sleep`, states `12 Hours` plainly, adds
`Rain & Thunder`, and closes with `(No Music)`. 59 characters — safe on mobile.

Do **not** use "8 HOURS" (the old thumbnail/metadata did) and do not promise more
than the file delivers. [Thumbnail policy](https://support.google.com/youtube/answer/9229980)
bans imagery that misleads about what's in the video, and inaccurate titles hurt
discoverability per YouTube's own title help.

## 3. Description

Live in `upload/metadata.json`. First two lines carry the keywords, then use
cases, chapters, asset credits, 3 hashtags. Official
[description help](https://support.google.com/youtube/answer/12948449): first few
lines are what viewers see, unique per video, 1–2 main words in title **and**
description, 5000 char max, use chapters and playlist links.

## 4. Tags — deliberately only 7

[YouTube: tags play a minimal role](https://support.google.com/youtube/answer/146402);
excessive tags violate spam policy. The old metadata had 30 — that was wrong.
Title + thumbnail + description do the work.

## 5. Hard limit discovered during the first upload (2026-11-22)

YouTube **removes** a video that is even slightly over 12 hours — our first
upload was `12:00:01` (12h plus AAC padding) and was auto-removed with "This
video was removed because it was too long". The workflow now renders
**11:59:00** (60s under the ceiling). The title still says "12 Hours"; if you
want strict literal accuracy, change it to "Nearly 12 Hours" (costs search
volume). Do not set `hours` such that the file reaches 12:00:00 again.

## 6. Settings that silently hurt you if missed

- **Audience: "No, it's not made for kids."** Required for every creator
  ([help](https://support.google.com/youtube/answer/9527654)). "Yes to be safe"
  kills comments, notifications, end screens and A/B testing, and reduces ad
  personalisation.
- **Custom thumbnail** — 90% of top performers have one
  ([help](https://support.google.com/youtube/answer/12340300)). Account must be
  verified. After publishing, use **Test & compare** (up to 3 title/thumbnail
  variants; picks on watch time, takes days to 2 weeks) if enabled.
- **End screen** requires ≥25s — 12h qualifies
  ([help](https://support.google.com/youtube/answer/6388789)).
- **Privacy private first** — then publish after you review in Studio.
- **Monetization reality:** [inauthentic content policy](https://support.google.com/youtube/answer/1311392)
  (July 2025) targets "repetitive or mass-produced" content with "minimal
  variation across videos". One 12h rain video is fine; a channel of near-identical
  rain uploads is the risk pattern. Vary footage and storm character between videos.
- YPP: 1,000 subs + 4,000 watch hours ([help](https://support.google.com/youtube/answer/72851)).
  New channel starts at zero; Feb 1 2027 terms update is coming.

## 7. Promotion after publishing

1. **Short first**: cut 20–30s of the best rain/thunder moment, publish as a Short,
   attach the **Related video** button pointing to the 12h video ([Creator Insider](https://youtu.be/ywYL5uuFBNc)). Pasted links in Shorts comments are not clickable.
2. Add to the playlist, end screen, cards, pinned comment.
3. Skip paid ads initially — low retention risk for no-voice ambience (judgment).
4. **Upload time is not a ranking lever** ("when you upload it doesn't really matter");
   evergreen ambience can get most views a month or later ([interview](https://youtu.be/rHLjxrbXmmY)).

## 8. What to measure

- 24h: impressions + CTR on Home/Suggested and in Subscriptions feed.
- Average view duration and where the retention graph drops.
- "How viewers find your videos" search terms → feed them into the next title.
- Judge at 30 days, not 30 hours.

## 9. Myths already checked (do not act on these)

- Tags "significantly affect ranking" — false.
- "First 150 characters" of description — no such rule.
- A magic upload time — no.
- Hashtags boost ranking — no, they are a display feature (3 max).
- A 10-minute video titled "10 hours" because viewers loop — misleading and a
  policy violation. (Now moot: the actual file is 12h.)
- "Longer videos are pushed by the algorithm" — YouTube says viewers on TVs drive
  that demand; it does not push length itself.
