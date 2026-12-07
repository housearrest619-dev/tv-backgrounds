---
name: humanize
description: Rewrite or review text so it reads like a careful human wrote it, not a chatbot. ALWAYS use this when drafting, replying to or editing any email, message, text, DM, letter or note that will be sent to another person, even when the user does not mention style. Also use when the user asks to "humanise", "humanize", "de-AI", "make this sound less like AI/ChatGPT", "make it sound natural/human", or to check a draft for AI tells, and on your own drafts of articles, bios, reports and posts that others will read. Based on Wikipedia's "Signs of AI writing" field guide.
---

# Humanize

This skill turns chatbot-sounding prose into plain, specific, human prose. Its checklist comes from Wikipedia's field guide [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup and licensed CC BY-SA 4.0. The word lists are quoted from that page as of December 2026.

## The core idea (read this first)

Language models drift toward the most statistically likely wording. Specific, unusual facts get replaced by generic, important-sounding claims. Wikipedia's example: "inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The text gets **less specific and more exaggerated at the same time**.

So humanizing is **not** swapping banned words for synonyms. The guide warns that scrubbing surface signs only hides the real problems. The real fixes are:

1. **Say the specific thing.** Replace claims of importance with the concrete fact that would show it: a name, a number, a date, what actually happened.
2. **Cut what can't be backed up.** Delete significance, legacy and "broader trends" claims that no source or fact supports. Don't paraphrase them.
3. **Say it plainly.** Use "is", "has" and "was". Use short, common words.

If the user supplied the text, keep their facts and meaning. Never invent specifics to replace vague claims. Where a vague claim has no fact behind it, delete it, or ask the user what the real detail is.

## Emails and messages

Every email or message you write for the user goes through this skill before you show it or save it as a draft. Beyond the checklist:
- Open the way a person would ("Hi Charlotte,") and get to the point in the first line. Don't open with "I hope this email finds you well" or "I wanted to reach out".
- Keep it as short as the purpose allows. No headings or bold in a normal email, and bullets only when listing several separate items.
- Close simply ("Thanks," or "Best,") and add the user's name if you know it. Don't end with "Please don't hesitate to reach out" or "Let me know if you have any questions" unless the user really wants a reply about something specific.
- Match the user's own tone and the relationship. Write casually to a friend and formally to a client. If the user has written to this person before, follow that thread's register.

## Workflow

1. Read the whole text once to find what it actually says.
2. Go through the checklist below and mark each hit.
3. Rewrite. Fix the content patterns (sections A and B) first, since they matter most. Then fix vocabulary and grammar (C), formatting (D) and chatbot leftovers (E).
4. Re-read the result aloud in your head. Check that it still says everything true the original said, and that the rhythm varies (see F).
5. Give the rewrite. If the user asked for a review, list the main changes briefly, grouped by pattern. Don't produce a long audit.

## Checklist

### A. Puffery: claims of significance, legacy and trends

Look for statements that an ordinary fact "represents", "reflects" or "contributes to" something bigger.

Words to watch: *stands/serves as*, *is a testament/reminder*, *a crucial/pivotal/vital/significant/key role/moment*, *underscores/highlights its importance/significance*, *reflects broader*, *symbolizing its ongoing/enduring/lasting*, *contributing to the*, *setting the stage for*, *marking/shaping the*, *represents/marks a shift*, *key turning point*, *evolving landscape*, *focal point*, *indelible mark*, *deeply rooted*, *forms part of the wider*, *distinction matters because*.

Related patterns:
- **"It shaped discussions about…"**: *has shaped conversations/discussions/debate about*, *generated debate about*, *prompted broader reflection on*, *raising questions about*. These are often followed by a list of three abstractions.
- **Biology and places**: belabouring a subject's role in "the ecosystem", its conservation status or its "rich cultural heritage" when there's nothing specific to say.
- **Hedged importance**: "Though it saw only limited application, it contributes to the broader history of…" Drop the whole sentence.

Fix: delete it, or replace it with the fact. "Founded in 1989, marking a pivotal moment in regional statistics" becomes "Founded in 1989."

### B. Hollow analysis and vague sourcing

- **Tacked-on "-ing" phrases** at the end of a sentence: *highlighting/underscoring/emphasizing…*, *ensuring…*, *reflecting/symbolizing…*, *contributing to…*, *cultivating/fostering…*, *encompassing…*, *enhancing…*, *valuable insights*, *align/resonate with*. Cut them, or turn them into a real claim with a source.
- **Vague connection** instead of a stated relationship: *in connection with/to*, *connected with/to*, *in association with*, *associated with*, *particularly/widely associated*. Write "was CEO of", "taught science at" or "founded".
- **Weasel attribution**: *Industry reports*, *Observers have cited*, *Experts argue*, *Some critics argue*, *several sources/publications* (when there are one or two), *such as* in front of what is actually the complete list. Name who said it, or drop it. Don't turn one reviewer into "critics".
- **Over-attribution and notability-waving**: *independent coverage*, *local/regional/national media outlets*, *music/business/tech outlets*, *trade publications*, *cited/featured/profiled in*. Say what the source reported, not what kind of source it is.
- **Source-identification filler**: *Databases/records/listings identify X as…*, *was identified by [source] as…*, *is listed in*, *his/her professional profile lists*. Just state the fact and cite it.
- **Online-presence filler**: *maintains an active/strong digital presence*, *social media presence*.
- **Hedging disclaimers**: *While specific details are limited/scarce…*, *not widely available/documented/disclosed*, *in the provided/available sources*, *based on available information*, *maintains a low profile*. Newer models add "corrective framings" such as *[claim] should be treated as … rather than …*, *…does not by itself establish…* and *should not be confused with*. If information is missing, leave the gap. Don't narrate it.
- **Formulaic challenges and outlook**: *Despite its…, X faces several challenges…*, *Despite these challenges*, *Challenges and Legacy*, *Future Outlook*, ending on vague optimism. Keep real problems, stated as facts. Drop the formula.

### C. Vocabulary and grammar

**AI vocabulary.** One or two of these is coincidence. Several together is one of the strongest tells:
*Additionally* (especially at the start of a sentence), *align with*, *boasts* (meaning "has"), *bolstered*, *crucial*, *deep dive*, *delve*, *emphasizing*, *enduring*, *enhance*, *fostering*, *garner*, *highlight* (as a verb), *interplay*, *intricate/intricacies*, *landscape* (as an abstract noun), *meticulous/meticulously*, *pivotal*, *robust*, *showcase*, *tapestry* (as an abstract noun), *testament*, *underscore* (as a verb), *valuable*, *vibrant*.

The list shifts with each model generation:
- 2023 to mid-2024: *delve, tapestry, testament, intricate, interplay, meticulously, garner, boasts, bolstered, key, landscape*
- mid-2024 to mid-2025: *align with, fostering, highlighting, showcasing, enhance, vibrant, underscore, pivotal, crucial*
- mid-2025 to mid-2026: *emphasizing, enhance, highlighting, showcasing*, plus notability and coverage phrases
- mid-2026 on (flagged as needing a better source on the page): *challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally*
- Grok in particular: *causal, empirical, correlate, underscore*

Take the list literally. Synonyms of these words aren't tells, and literal uses such as "underscore" meaning an underline are fine.

**Promotional or travel-guide tone** (older output, still common): *boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array*.

**Avoiding "is" and "are".** *serves as / stands as / marks / functions as / operates as / represents [a]*, *boasts / features / maintains / offers [a]* used to mean "has", *refers to* in an opening sentence, *ventured into politics as a candidate* (meaning "was a candidate"), *began his career as* (meaning "was"). Put back "is", "are", "was" and "has".

**Negative parallelisms.**
- *Not only … but also …*, *It's not just X, it's Y*
- *It's not X, it's Y*, *no X, no Y, just Z*, *X isn't A — it's B*
- *Y rather than X*, which is especially common in recent output
Keep one only when it corrects a misconception the reader actually holds. Otherwise state Y directly.

**Rule of three.** Lists of three adjectives or three short phrases ("authenticity, consent, and dignity") used to make thin analysis look thorough. Use the number of items there really are. Often that's one.

**Elegant variation** (older models): rotating synonyms for the same thing ("the company… the firm… the organization… the enterprise"). Pick one name and repeat it.

**Section summaries**: *In summary*, *In conclusion*, *Overall*, and paragraphs that end by restating themselves. Delete them.

### D. Formatting and punctuation

- Title Case Headings. Use sentence case.
- **Boldface** scattered through prose, or literal `**asterisks**` where markdown doesn't render.
- Inline-header vertical lists ("- **Topic:** sentence…") where a paragraph would do.
- A top-level heading that repeats the title, or several top-level headings.
- Emoji at the start of headings or list items.
- Curly quotes (“ ” ’) when the rest of the document uses straight ones. Match the surrounding text.
- **Em dashes**: overuse, especially spaced ones ( — ) used for punch where a comma, colon or brackets would do. The opposite extreme is also a tell now: newer models avoid dashes entirely and use only commas and full stops. Aim for a normal mix of punctuation.
- **Sentence rhythm**: newer models write uniform 8–20-word sentences. Vary the length.
- `utm_source=chatgpt.com` / `utm_source=openai` / `utm_source=copilot.com` / `referrer=grok.com` in links. Strip the tracking parameter.
- Placeholders that were never filled in: `[Your Name]`, `INSERT_SOURCE_URL_HERE`, `2025-xx-xx`, `example.com/source1`.
- Footnote back-arrows (↩) pasted from a chat interface.

### E. Chatbot leftovers addressed to the user

Delete anything meant for the person who prompted the bot rather than for the reader:
*I hope this helps*, *Of course!*, *Certainly!*, *You're absolutely right!*, *Would you like…*, *Is there anything else…*, *Let me know…*, *Here is a…*, *more detailed breakdown*, *Here's a template…*, *check/verify/confirm … before publishing/submitting*, *As an AI language model…*, *I'm sorry, but I can't…*, "In this section, we will discuss…" previews, and notes like "Delete this section before submission".

In replies and comments, also watch for customer-service register: "I have carefully reviewed…", apologising for inconvenience you "may have" caused, "If there are specific issues, please point them out", and splitting a short reply into titled sections.

### F. What human writing tends to have (move toward these)

Wikipedia found these more common in human-written text than in AI text:
- **Plain is/has sentences**: "there is a", "it has a".
- **Plain verbs over stiff ones**: *wrote* (not *authored*), *moved* (not *relocated*), *used* (not *utilized*), *tried* (not *attempted*), *died* (not *passed away*).
- **Definite claims, where true**: "one of the best", "is the only", "was the first". AI hedges toward bland. A human commits to a fact that can be checked.
- **Ordinary qualifiers**: *very*, *perhaps*, *tends to*.
- **Some ordinary wordiness**: "as a result of", "in order to", "the fact that". Don't scrub these out. Perfectly tight prose is not more human.
- **Repetition of the right word** rather than a parade of synonyms.
- **Specifics**: names, numbers, dates, places, concrete detail, even when they're unglamorous.

## Things that are NOT tells (don't "fix" these)

The guide lists these as unreliable:
- Perfect grammar.
- Mixing casual and formal registers.
- "Fancy" or academic vocabulary in general. Only the specific words above count.
- A sentence-opening *Additionally* or *Notably* on its own.
- Missing citations, or present ones.
- One em dash.

Don't roughen good writing, add deliberate typos or strip all punctuation variety to "seem human". That makes the text worse and is itself a pattern.

## Caveats

- These are signs, not proof. Humans write like this too, and models learned it from human text. When reviewing someone else's text, don't tell the user it was AI-generated on the strength of style alone. AI detectors and human judges are both unreliable.
- The patterns change as models change (dashes, *delve*). Treat the dated lists as a guide to what to look for, not a complete one.
- The guide was written for encyclopedic writing. For fiction, marketing copy or casual posts, keep the spirit (specific over generic, plain over puffed-up, no leftover chatbot talk), but adjust the register to the genre.

## Example

Before:
> Nestled in the heart of the valley, the village boasts a rich tapestry of history. Founded in 1342, it stands as a testament to the region's enduring resilience — marking a pivotal moment in local governance. Additionally, the village maintains an active social media presence, highlighting its vibrant community, cultural heritage, and commitment to sustainability.

After:
> The village, in a valley, was founded in 1342.

The rewrite is short because the original had one fact in it. Everything else was puffery, so ask the user for real details (population, landmarks, what happened in 1342) instead of inventing them.
