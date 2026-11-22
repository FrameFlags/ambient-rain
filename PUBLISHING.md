# PUBLISHING PLAYBOOK — rain-for-sleep video

Research date: 2026-11-22. Sources are linked inline. Anything marked **judgment** is
my recommendation, not something YouTube states as fact.

---

## 0. The one thing to decide before anything else

The finished local file is **10 minutes**. In this niche that is a real handicap,
not a small detail. A YouTube search for `rain sounds for sleeping 10 minutes rain
thunder no music` returned (views at time of check):

| Video | Runtime | Views |
|---|---|---|
| 10 Hrs (NO ADS) of Light Rain and Thunder with Black Screen | 10:03:49 | 8.5M |
| 30 MINUTES Gentle Rain at Night | 30:18 | 27.4M |
| 30 MINUTES Rain Sounds (no music or thunder) | 30:10 | 20.6M |
| 10 Minutes of relaxing rain sounds for Meditation | 10:00 | 1.6M |
| 10 Minutes of Rain and Thunderstorm Sounds For Focus | 10:00 | 2.6M |
| 10 Hours Rain & Thunder | 10:00:00 | 21.4M |
| 8:00:14 Rain Sound On Window with Thunder | 8:00:14 | 143M |
| 3 Hours of Gentle Night Rain | 3:01:36 | 253M |

Honest read: multi-hour videos own this search. The genuine 10-minute videos are
in the low millions *and they are 7–15 years old*, i.e. they accumulated that over
a long time. YouTube's own position is that it does **not** push longer videos as
such — "people are watching on television and they want longer videos… YouTube
isn't pushing them" (Todd Bouwmeester, Sr Director Growth & Discovery,
https://youtu.be/rHLjxrbXmmY). But viewer demand in this genre is for long sessions.

**Options (judgment):**
1. Publish the 10-minute file as an honest, well-optimised first upload and treat it
   as a channel/SEO foothold. Fine, but expect a low ceiling.
2. Publish the 10-minute file **and** generate a 1–3 hour or 8 hour version **on GitHub
   Actions** (never locally — see the stored constraint), then publish the long one
   as the main video and the 10-minute as a Short/teaser. This matches the niche.

Do **not** label a 10-minute video "10 hours" because "viewers can loop it". That is
misleading metadata: [Thumbnail policy](https://support.google.com/youtube/answer/9229980)
and [spam policy](https://support.google.com/youtube/answer/1311392) both apply, and
it is a monetization-review red flag.

---

## 1. How YouTube actually decides distribution

Official [How YouTube search works](https://support.google.com/youtube/answer/16090438):
three things — **relevance** (title, tags, description, video content), **engagement**
(especially watch time for a given query), **quality** (expertise / authority /
trust). YouTube also says it does not accept payment for better organic placement.

Official [recommendation system post](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/):
signals include clicks, watch time, shares, likes, dislikes and survey-based "valued
watch time". There is **no published formula** — anyone selling a magic recipe is
guessing.

Fact-check of the folklore (verified against YouTube Help + Creator Insider):
- **Tags:** "[title, thumbnail, description] are more important… tags play a minimal
  role" ([help](https://support.google.com/youtube/answer/146402)). YouTube's Todd
  Bouwmeester: creators "spend 99% of their metadata time on the thumbnail and title…
  otherwise, I wouldn't sweat it" ([Creator Insider](https://youtu.be/S0N6nC7heqc)).
- **"First 150 characters":** Help only says "use the first few lines". No magic
  number, no ranking weight ([help](https://support.google.com/youtube/answer/12948449)).
- **Upload time:** "when you upload it doesn't really matter"; evergreen videos often
  get most views a month or later ([interview](https://youtu.be/rHLjxrbXmmY)).
- **Longer videos rank better:** false as a rule; see §0.
- **Hashtags:** up to 3 displayed above the title; a display feature, not a ranking
  boost ([help](https://support.google.com/youtube/answer/7457584)).
- **Shorts → long-form:** real, use the **Related video** button in the Short
  ([Creator Insider](https://youtu.be/ywYL5uuFBNc)). Links pasted in Shorts comments/
  descriptions are **not clickable**.

---

## 2. Copy-paste title options

Guidance: [Thumbnail & title tips](https://support.google.com/youtube/answer/12340300)
— be accurate, be succinct, put the most important words first, limit ALL CAPS and
emoji, choose a *searchable* or an *intriguing* title deliberately.

Pick one (all honest about runtime):

1. `Rain Sounds for Sleep — 10 Minutes of Rain & Distant Thunder (No Music)`
2. `Rain Sounds for Sleeping | 10 Min Forest Rain & Thunder, No Music`
3. `10 Minutes Rain & Thunder for Sleep | Calm Forest Rain Sounds (No Music)`
4. `Rain for Sleep, Study & Focus — 10 Minutes of Rain & Distant Thunder`

**Recommended: #1.** "Rain Sounds for Sleep" is the main search phrase, runtime is
honest, "No Music" is a differentiator viewers actively filter for.

---

## 3. Copy-paste description

Official [description tips](https://support.google.com/youtube/answer/12948449): first
few lines describe the video, unique per video, 1–2 main words in both title and
description, max 5000 chars, use chapters and playlist links.

```
10 minutes of steady forest rain with distant thunder. No music, no voice, no talking — just rain.

Recorded and mixed for sleep, study, reading and focus. Put it on, turn the screen down, and drift off.

00:00  Rain begins
00:02  Title
00:12  Rain continues

If you want longer sessions, see the Rain for Sleep playlist: [PLAYLIST LINK]

🎧 Sound (all cleared for commercial use):
Rain bed: "Rain (1).ogg" by ezwa — public domain, Wikimedia Commons.
Rain on window: "Rain against the window.ogg" by cori — public domain, Wikimedia Commons.
Gentle Rain 01 by DRAGON-STUDIO — Pixabay Content License.
Heavy Rain by DonRain — Pixabay Content License.
Thunder: "210907 Thunder, various rolling cracking distant, roof, TORONTO 11pm" by TRP — CC0, Freesound (sound 616987).
Footage: Pexels license (Vũ Ngọc Long and contributors).

No copyright music. No ads in the audio.

#RainSounds #SleepSounds #RainAndThunder
```

(Three hashtags max; they are a display feature, not a ranking trick.)

---

## 4. Tags (small on purpose)

5–8 tags only. Official guidance says tags matter most for common misspellings.

```
rain sounds, rain sounds for sleep, rain and thunder, sleep sounds, forest rain, rain no music, rain ambience, rian sounds
```

Do not stuff 30 tags — [excessive tags are against spam policy](https://support.google.com/youtube/answer/146402).

---

## 5. Thumbnail

- 1280×720, JPG/PNG, under the upload limit, from the actual video ([spec](https://support.google.com/youtube/answer/72431)).
- Real frame: misty forest + visible rain. Rule of thirds, high contrast, legible at 120px.
- Minimal text: `10 MIN RAIN` or `RAIN · THUNDER`. No "8 HOURS", no fake progress bar.
- Custom thumbnails require a verified account.
- After upload, use **Test & compare** to A/B test up to 3 thumbnails/titles; tests take days to 2 weeks and pick on watch time ([help](https://support.google.com/youtube/answer/16391400)). "90% of the best-performing videos have custom thumbnails" — that means *custom*, not necessarily *text-heavy*.

---

## 6. Upload settings checklist

- [ ] Audience: **"No, it's not made for kids."** Required to set explicitly, even if you don't make kids' content ([help](https://support.google.com/youtube/answer/9527654)). Setting "Yes" disables comments, notifications, personalised ads, end screens and A/B tests. Official FAQ: "A video is not necessarily made for kids just because it's safe/appropriate for everyone" ([help](https://support.google.com/youtube/answer/9528076)).
- [ ] Title = option #1 above. Exact 10-minute runtime in title/description/thumbnail.
- [ ] Description = §3, with a real playlist link.
- [ ] Tags = §4.
- [ ] Thumbnail = §5.
- [ ] Category: "Entertainment" or "Film & Animation" (judgment — ambient soundscapes aren't music in the Content-ID sense).
- [ ] Language: English. License: **Standard YouTube License** (CC BY is blocked if there is any Content ID claim).
- [ ] Allow embedding: on. Allow comments/notifications: on.
- [ ] Add to playlist "Rain for Sleep & Focus" at upload.
- [ ] End screen (last 5–20s): subscribe element + playlist element. Requires ≥25s runtime — 10 min qualifies ([help](https://support.google.com/youtube/answer/6388789)).
- [ ] Pinned comment: "Sleep well 🌧️ Want a longer version? It's in the playlist."
- [ ] File is MP4 / H.264 / AAC-LC, 1920×1080, 60fps — matches [recommended upload settings](https://support.google.com/youtube/answer/1722171).

---

## 7. Promotion plan (no paid ads needed at launch)

1. **Short first, long second.** Cut the best 20–30s of rain/thunder into a Short, add a
   **Related video** link pointing to the 10-minute video, and a CTA. That is the
   officially documented way Shorts feed long-form ([source](https://youtu.be/ywYL5uuFBNc)).
2. **Playlist everything.** Group related uploads; playlists drive session watch time.
3. **End screen + cards** to the playlist and channel.
4. **Community post** on upload day with the thumbnail and one sentence.
5. **YouTube Studio → Promotions** or Google Ads is available ([help](https://support.google.com/youtube/answer/141808)), but for a no-voice ambient video paid traffic usually has poor retention — spend only after organic data says the video converts. (judgment)
6. Do not spam forums or subreddits with links.

---

## 8. Monetization & policy risks — read before scaling

- [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392),
  July 15 2025 update: "repetitious content" was renamed **"inauthentic content"** and
  explicitly covers content that is "repetitive or mass-produced". Reviewers check for
  content that is "not mass-produced, generic, repetitive, or manipulative" and videos
  with "minimal variation across videos". **A single rain video is not automatically
  disqualifying, but a channel of near-identical rain loops is exactly the pattern
  described.** Add real variation between uploads (different storms, different
  footage, commentary-free but distinct character), or monetization may be withheld.
- [YPP eligibility](https://support.google.com/youtube/answer/72851): 1,000 subs +
  4,000 qualified watch hours in 12 months, or 1,000 subs + 10M Shorts views in 90
  days. A new channel starts at zero. Also note the announced **Feb 1, 2027** YPP terms
  update — re-read the page before applying.
- Copyright: every asset in this build is cleared — Freesound CC0 (rain + thunder),
  Wikimedia public domain, Pixabay Content License, Pexels license. Keep the credit
  block in the description; it is both good practice and evidence of provenance.
- "Only music and sound effects from the Audio Library are known to YouTube to be
  copyright-safe" ([help](https://support.google.com/youtube/answer/3376882)); our
  CC0/PD sources are legally fine, but YouTube does not pre-clear them — keep records.

---

## 9. Measure after 24/48/168 hours

- **Impressions + CTR on Home/Suggested in the first 24h**, and CTR in the Subscriptions
  feed — the exact metrics YouTube recommends for title/thumb testing
  ([help](https://support.google.com/youtube/answer/12340300)).
- Average view duration and the retention graph (where people leave).
- "How viewers find your videos" search terms — then adjust the next title/description
  to include the terms people actually used ([help](https://support.google.com/youtube/answer/12948449)).
- Evergreen ambience can grow for months — judge at 30 days, not 30 hours.

---

## 10. Go/no-go checklist

- [ ] Runtime in title/description/thumbnail says **10 minutes**. Nothing says 8 hours.
- [ ] All assets cleared, credits in description, no quarantined files.
- [ ] Audience set to "No, not made for kids".
- [ ] Custom 1280×720 thumbnail created; Test & compare enabled if available.
- [ ] Playlist, end screen, pinned comment ready.
- [ ] One Short with a Related-video link prepared.
- [ ] Decision made on 10-min-only vs. cloud-rendered long version (§0).
