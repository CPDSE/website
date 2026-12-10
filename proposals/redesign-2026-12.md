---
title: "Website redesign proposal, December 2026"
published: false
sitemap: false
---

# cpdse.dk: redesign proposal, December 2026

Step 2 of the redesign. It builds on the council audit in [`audit-2026-12.md`](audit-2026-12.md) and on Morten's seven decisions recorded there. This is a proposal. Nothing on the live site is changed by it.

A rough mock of the new front page is in [`_mock/front-page.html`](_mock/front-page.html). Open it in a browser.

## The proposal in short

1. **One sentence to be known for:** CPDSE is where people in pharma learn to work with data.
2. **Doors by visitor.** The navigation becomes *Teach*, *Learn*, *Events*, *News*, *About*. About 25 hand-written pages become 9.
3. **Content that changes comes from data.** People, circles, events, calls and headline numbers each have one source and one owner. Pages are generated from them.
4. **Same brand, calmer pages.** The greens, the gold and the logo stay. Pages become light and quiet, with four templates instead of eight looks.
5. **Change how the site is built.** The limit today is GitHub's built-in build, more than Jekyll itself. Move the build to GitHub Actions, and rebuild the templates in Astro.
6. **Four phases.** Data first, then the new shell, then the teacher site and launch, then a light routine.

## 1. Positioning

### Who the site is for

In this order, as decided:

1. **Teachers** at the pharmaceutical schools at UCPH and SDU. Many are unsure about data science. They need a concrete offer, an example from a course like theirs, the cost in time and a person to write to.
2. **Students.** They need a place to start today and something to show up to this month.
3. **Peers and funders.** They need to see, in two minutes, what CPDSE is and what it has delivered.
4. **CPDSE's own people.** They need a correct picture of who is who and how the centre works. It is public, but not in the way of the others.

### What CPDSE should be known for

> CPDSE is where people in pharma learn to work with data.

Three things carry that sentence:

- **We help teachers bring data science into their own courses.** This is the main service, and the proof is the list of courses already changed.
- **We give students a safe place to start.** Code clubs, help with projects, and open material.
- **Everything we make is open.** Teaching material, models and code can be reused by anyone.

The current tagline stays: "Pharma is full of data, but not data science." Every council seat understood it at once.

### What CPDSE is not, on this site

- **Not a research institute.** Research is summarised in a few lines, with links to the researchers' own pages. The site carries no publication lists and no group pages.
- **Not the centre of pharmaceutical education.** The schools own their programmes. CPDSE is a service that runs through them. The site should sound like a helpful colleague, not like a new institution.
- **Not an organisation chart.** How CPDSE is organised is there for those who look for it. It is not the story the site opens with.

### Tone

- Write to "you". Say what happens next and what it costs in time.
- Explain or avoid tool names (Quarto, Shiny) on pages for teachers.
- Show proof before philosophy: named courses, named colleagues, dated events.

## 2. Information architecture

### Navigation

Today: News & Events | Perspectives | About | Resources | Services | Contact.

Proposed: **Teach | Learn | Events | News | About**, with a *Contact* button.

### Site map

| Page | What is on it | Made from |
|---|---|---|
| `/` Home | The message. Three doors: I teach, I study, I am curious. Next events. What we have delivered. Latest news. | Events, numbers and news data |
| `/teach/` | The offer to teachers: what we do, the steps, the time it takes, courses already changed, staff workshops, who to write to. | Hand-written, plus the list of changed courses |
| `/teach/models/` | The teacher's guide, now hidden at `/reference-models/`. Public, and generated from the core models. | `cpdse-reference-models` |
| `/learn/` | Start here (Python or R). Code clubs at KU and SDU with the next date. Help with your project. Projects and scholarships. | Hand-written, plus events and calls data |
| `/learn/resources/` | The learning resources library. | `learning_resources.json` (as today) |
| `/learn/projects/` | Open student projects, one page each. | Project files (as today) |
| `/events/` | The calendar, and the archive of past talks. | The calendar |
| `/news/` | News and perspectives in one feed, with a filter. | Post files (as today) |
| `/about/` | What CPDSE is. Results so far. People in short. Research in short, with links out. Funders. Work with us (fellows, industry). | Hand-written, plus numbers and people data |
| `/about/people/` | The directory, grouped by circle. | Handbook export |
| `/about/how-we-work/` | Circles, leads, roles and responsibilities. Linked from About and the footer only. | Handbook export |
| `/contact/`, `/privacy/` | As today. | Hand-written |

Hand-written pages: 9 (home, teach, learn, events intro, news intro, about, contact, privacy, visual identity). Everything else is generated.

### What moves, merges or goes

| Today | Proposal |
|---|---|
| Curriculum Development, People Development | Merge into `/teach/` |
| `/reference-models/` (hidden) | Becomes `/teach/models/`, public, generated from the core models |
| Code club hub, KU page, SDU page | One section on `/learn/`. The KU page keeps its voice and loses its separate layout |
| Learning Resources | Moves to `/learn/resources/` |
| Project Opportunities | Moves to `/learn/projects/` |
| Scholarships, AI Drug Design Course | Become dated *calls*. Each opens and closes by its dates |
| Join Us | Dissolves. Students go to `/learn/`, teachers to `/teach/`, industry and fellows to About |
| Fellow Program, Funding | Become sections of About |
| Researchers & Units | Becomes a short section of About with links out. PhD projects become a plain list |
| Publications layout, script and data | Removed |
| News & Events | Split into `/events/` and `/news/` |
| Perspectives | Folded into `/news/` as a type. The articles keep their addresses |
| Visual Identity | Stays as a page, linked from the footer only |
| `alternative_about.md`, `_preview/`, the old root guidance files | Removed |
| People (radial view) | Replaced by a plain directory that works without JavaScript |

Every old address gets a redirect to its new home.

### One source for each kind of content

| Content | Single source | Owner | How it reaches the site |
|---|---|---|---|
| People, circles, roles and responsibilities | The CPDSE handbook | Jeppe and Cecilie for people data. The handbook's owner for circles and roles | The handbook writes a public export (name, title, affiliation, role, circle). The site reads only that file |
| Events, code club dates, talks | One Basecamp schedule for public events, with the type at the start of each title | Jeppe and Cecilie | Read at build time. Past talks come from the same calendar. No hand-typed lists |
| Calls and courses with deadlines | One small file per call, with `opens` and `closes` | Whoever runs the call | The build marks each as open or closed. The site rebuilds every night, so nothing stays "open" after its deadline |
| News and perspectives | One file per post (as today) | Jeppe and Cecilie | As today |
| Headline numbers | Counted from the data above | No one. They are computed | People from the export, courses from the list of changed courses |
| Courses changed with CPDSE | One list, shared with the education overview | The curriculum contacts | Shown on `/teach/` as proof |
| Core models and the teacher's guide | `cpdse-reference-models` | The models' owner | Generated at build time |
| Learning resources, student projects | Files in this repo (as today) | Website editor | As today |

Two rules follow:

- **The privacy filter sits in one place.** The handbook decides what is public and writes the export. The website never sees private fields.
- **A date is never typed into a sentence.** It goes in a data field, and the page prints it.

## 3. Design direction

### What stays, so the site is recognised

- The logo, unchanged.
- The four greens and the gold.
- The serif display type for headlines (DM Serif Display).
- The tagline and the front-page data story.

### What changes in both options

- **Text colour rules.** Gold, sand and ivory are for accents and large headlines on forest green only. Body text is charcoal on light backgrounds and soft white on dark ones. This fixes the contrast failures and keeps the palette.
- **Body type.** Verdana is replaced by a modern, open-licence sans (for example Source Sans 3), self-hosted. Mono type is kept for small labels, at 13 px or more.
- **Four templates:** home, page, article, and list (for generated indexes).
- **No scroll effects.** Content is simply visible.
- **A plain mobile menu.** Full width, large tap targets.
- **No third-party embeds.** The footer maps become a static image with a link.
- **One stylesheet built from tokens,** in place of 14 files.

### Option A: quiet and editorial (recommended)

Light pages. Forest green is used for the hero and the footer only. Gold is the single accent. Large type, generous spacing, and lists with dates in place of card grids. The front page is the message, three doors, what is on, and what has been delivered.

- **For it:** the easiest to keep. It suits a site where most content is generated. It reads well on a phone.
- **Against it:** less showy than today's long front page.

The mock in `_mock/front-page.html` shows this option.

### Option B: the map

The same base as option A. In addition, one diagram becomes the way into the site: the stages a medicine passes through, taken from the core models, with data science drawn as a thread through them. A visitor picks a stage and sees the courses changed there, the material and the people.

- **For it:** distinctive, and it shows where data science meets each field.
- **Against it:**
  - It depends on the stage model being settled, including its name.
  - It needs every course, resource and person tagged by stage, which is new upkeep.
  - It can make CPDSE look like the centre of the field, which is the wrong message to teachers.

### Recommendation

Build option A. Use the stage diagram from option B in one place only: on `/teach/`, as the question "where does your course sit?". The hidden teacher's guide already works this way. Extend it later if the tagging proves easy to keep.

## 4. How the site is built

### Is Jekyll too big a constraint?

Partly. The larger limit is how GitHub builds the site today, which is the built-in "legacy" Pages build. It means:

- **An old, fixed Jekyll** (3.10) with a short list of allowed plugins.
- **No build step.** The site cannot fetch the handbook export, the calendar or the core models when it builds. Anything generated must be committed by hand or by a bot. That is why the teacher's guide is committed as built files, and why the calendar bot fills the history of `main`.
- **No checks.** Nothing stops a broken link, a missing date or a closed call shown as open.

Jekyll adds limits of its own. Its template language is weak for building pages from data, and it cannot check that a data file has the fields a page needs.

### Three options

| | 1. Stay as today | 2. Jekyll, built by GitHub Actions | 3. Astro, built by GitHub Actions |
|---|---|---|---|
| Content files (`.md` with YAML) | Stay | Stay | Stay, moved once |
| Fetch data at build time | No | Yes | Yes |
| Nightly rebuild, link and date checks | No | Yes | Yes |
| Data checked against a schema | No | With a separate script | Built in. A call without a closing date fails the build |
| Pages from data (people, circles, calls) | Awkward | Possible with plugins | Simple |
| Work to get there | None | Small | All templates rewritten |
| New tooling for the team | None | None | Node |

### Recommendation

- **Move the build to GitHub Actions in any case.** This removes the real limit, and it is needed for every single-source idea in this proposal.
- **Rebuild the templates in Astro.** The redesign replaces 15 layouts and 21 includes with four templates, so the templates are rewritten either way. Astro checks every data file against a schema, and this is the direct cure for what the audit found: stale dates, missing fields and numbers that disagree. Editors still edit `.md` files in GitHub, as today.
- **Fallback:** if the team prefers to stay with what it knows, option 2 delivers most of the gain. The schema checks then run as a separate script.

Costs and risks of Astro, plainly:

- A Node toolchain that needs occasional updates. Dependabot and a small dependency list keep this low.
- The team knows Jekyll today. Template work would mostly be done with AI help and reviewed by the website editor.
- The teacher's guide has its own Python generator. It can run as a build step first and be folded in later.

### Getting data from private repos

The handbook and the core models are private repos today. The site can read from them in two ways:

- **A read-only key** that lets the website build fetch them.
- **A push from the source:** the handbook's own workflow writes the public export and opens a pull request on the website.

For people data the second is safer, because only public fields ever leave the handbook. For the core models the first is simpler, and it is not needed at all once that repo is public.

## 5. Phased plan

Months are a guide. The order matters more than the dates.

### Phase 0: now (December)

- Merge the quick fixes (PR #61).
- Morten decides the open points below.
- Tell Jeppe and Cecilie about their ownership before this proposal is shared more widely.

### Phase 1: data first (January, after the sign-off of roles and responsibilities)

| Work | Who |
|---|---|
| Handbook writes the public export: people, circles, roles and responsibilities | Handbook owner, with AI help |
| Publish "How we work" from that export. It can go on the current site first, so it does not wait for the redesign | Website editor |
| Set up one Basecamp schedule for public events, with the naming rule. Add the code club dates | Jeppe and Cecilie |
| List the courses changed with CPDSE, shared with the education overview | Curriculum contacts |
| Move the build to GitHub Actions, with a nightly rebuild and a link check | Website editor, with AI help |

### Phase 2: the new shell (February)

| Work | Who |
|---|---|
| Build the four templates and the new stylesheet, on a preview address | AI-assisted build, reviewed by the website editor |
| Write `/teach/`, `/learn/` and `/about/` from the existing text | Website editor. Curriculum contacts for `/teach/` |
| Move news, perspectives, projects and resources across | Mechanical |
| A second council review on the preview, with the same six seats | AI-assisted |

### Phase 3: teacher's guide and launch (March)

| Work | Who |
|---|---|
| Settle the review labels on the core models. Make the guide public and generated | Models' owner |
| Redirects from every old address. Launch | Website editor |
| Remove old layouts, styles, scripts and guidance files. Rewrite the repo's `CLAUDE.md` for the new design | AI-assisted |

### Phase 4: keeping it (from April)

- **Every night:** the site rebuilds. Calls close by themselves. Past events move to the archive.
- **Every change:** the build checks links, dates and data fields before anything goes live.
- **Every season:** one short review by the owners. Is the calendar filled for the season? Are the people correct? Is there at least one news post?
- **Target:** two editor days per season.

## 6. Decisions

### Decided (Morten, 5 Dec 2026)

- **Build:** Astro, built by GitHub Actions.
- **Design:** option A, with the stage diagram on `/teach/` only.

- **Navigation words:** *Teach* and *Learn*.
- **People page:** a plain directory. The radial view goes.
- **Handbook export:** yes. The handbook pushes a public export to the website. Lykke, Morten or Jeppe approves what is in it.
- **Changed courses:** they are named on `/teach/`. The teachers have consented.
- **Language:** English, with single articles in Danish marked as such.
- **Preview:** a preview site is set up under the CPDSE organisation on GitHub.

- **Routes that were unknown (accepted 5 Dec 2026).** The picture is in [`_mock/data-routes.html`](_mock/data-routes.html).
  - *Wider community of people:* one table in the handbook, kept by Jeppe and Cecilie, read by the export. It also carries the short research list, checked by the Research Community leads each season.
  - *Courses changed with CPDSE:* one CSV in the `education_overview` repo, read by both the overview site and the website.
  - *Courses in git:* one agreed GitHub topic on the course repos in CPDSE-EDUX. The build lists the public repos that carry it.
  - *App collection:* a short list file of public teaching apps, kept by the infrastructure area.
  - *Metrics:* the site shows only what the build can count from the other routes. Anything more waits for the metrics framework.

### The calendar: can it be a Basecamp calendar?

Yes, on four conditions. This replaces the separate calendar the site mirrors today, so the team keeps one tool less.

1. **One schedule holds public events only.** Basecamp has a schedule per project. Everything on the chosen one appears on the website, so it must be a dedicated one (for example a project called "Public events"), and everyone must know that.
2. **The build reads it through Basecamp's API,** with a key stored as a secret in GitHub. The key should belong to a shared service account, so it does not break when a person leaves.
3. **A naming rule gives the category.** Basecamp entries have no category field. The title starts with the type, for example "Code club KU:" or "ConvergenceTalk:". The build fails on an entry it cannot place.
4. **Only public fields are read:** title, time, place and description. Participants and comments are never read.

To check in phase 1: that the API returns recurring events in a usable form, and that a shared service account can be added to the Basecamp account.

## Build status (5 Dec 2026)

- **Preview:** https://cpdse.github.io/website-next/ (marked noindex). The code is in the private repo `CPDSE/website-next`.
- **Built:** the Astro shell with the four templates; Teach, Learn, Events, News and About; the people directory; learning resources; student projects; news and perspectives; scholarships, the drug design course, the fellow programme, visual identity, contact and privacy. GitHub Actions builds it on every change and every night.
- **Checks in the build:** content fields, and every internal link. A failure stops the deploy and the last good version stays up.
- **From data:** events from the calendar, calls that close by date, numbers counted at build, the data story chart, and the course list read from CPDSE-EDUX on GitHub.
- **Old addresses:** every moved page redirects to its new home.
- **Content source:** this repo. The build copies posts, projects, data files and images from `main` here, so the preview always shows current content.
- **From the handbook:** People and "How we work" are built from the handbook export in `_data/handbook/` here (approved by Morten on 5 Dec 2026). A new export is added by pull request after approval.
- **Ready but switched off:** events read a calendar link as soon as `EVENTS_ICS_URL` is set.
- **Teacher's guide:** served at `/teach/models/`, copied from `reference-models/` here, with redirects from the old addresses. It is rebuilt from the current core models (pull request 64, merged). A step after the build gives every guide page the site's header, footer, fonts and greens; the guide's own menu stays as a section menu. The generator is not changed.
- **Services:** three service cards on the front page and on Teach, generated from the handbook export (promise, leads). Research Group Strategy Consulting is on hold and is left out everywhere on the site; the handbook says so.
- **Pictures and graphics:** real photos through an image pipeline, illustrations drawn in code where no photo exists, graphics from data (life of a medicine, events year, people by university), motion with GSAP, new self-hosted fonts (Fraunces, Geist). Reviewed in three rounds by a separate reviewer. `PHOTOS.md` in `website-next` lists the pictures to take next.
- **Not built yet:** the list of changed courses and the apps list. The text on Teach, Learn and About is a first draft.

## 7. What this proposal leaves out

- Final text for any page.
- The final look. The mock shows a direction, not a design.
- Any change to the handbook or the core models themselves.
