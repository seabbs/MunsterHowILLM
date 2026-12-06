# The brief

A virtual talk for the monthly seminar of the Institute of Epidemiology and Social Medicine, University of Münster, and IMMIDD (Interdisciplinary Center for Mathematical Modeling of Infectious Disease Dynamics).
Monday 7 December 2026, 13:00 CET (12:00 UK).
45 minutes plus discussion.
Sam Abbott only as author (the HPRU deck was with Sebastian Funk, so credit Seb where its slides are reused).

## What the hosts asked for

Veronika Jäger (invitation, 28 October 2026):

> At our institute, we're trying to make more use of generative AI in our day-to-day research, and I think we could learn a lot from your experience.
> We'd love to hear about your experiences and also practical examples of how you use LLMs and coding agents, what works well, what doesn't, how you set up your workflows etc.
> Something along the lines of your "How I am LLM" talk, perhaps combined with material from other talks (e.g. the "Infectious disease modelling in the age of AI" one), would be great.

Janik Suer (3 November 2026), after seeing the HPRU slides:

> It would be nice to dive a little deeper into how the individual agents are set up and how prompting works (the nitty-gritty details).
> It would also be helpful to touch on how these agents assist outside of direct modeling tasks, such as in everyday work (writing emails, etc.).

The audience are epidemiologists and modellers starting to use generative AI.

## Sam's plan, 6 December 2026 (typos corrected)

> I think I basically want the first 10 minutes of the talk to be this talk as is basically: https://samabbott.co.uk/HPRUNetworkAgentsandIDM/ then dig into a few examples.
>
> Maybe my recent work on chronodist, where basically we had a few conversations with the authors of chronofix that you could do x, y, z and they had capacity and other constraints so didn't explore, but now with agents you can take those things and churn over a weekend whilst at the allotment and produce something of pretty high standard.
> The x, y, z are basically the points in the news for that package, i.e. could be marginal, could be epidist extension etc.
>
> Our Ebola forecasting hub stuff is: we came back from holiday and got blindsided that there was going to be a hub.
> We had been doing the modelling referred to in the first part of the talk but couldn't submit, as they had their own target with a simple biased imputation method we didn't have in our main model, so we needed something new.
> We could have adapted but instead wanted to test this idea that language porting is now trivial and maybe public health institutes etc. can just host their own code, in this case PyRenew, and port in anything they want.
> So we implemented something like our Julia model in PyRenew and then added in work from our epinowcast Stan package to get more believable delays.
> At the same time the hub didn't have a nowcast baseline and we have been arguing this is very important in our recent paper.
> As this project was now in Python due to PyRenew we wanted a single language, so again we language-ported baselinenowcast to Python, having to make adaptations for the small counts etc.
>
> Then some slides on the fine-tuning project, what it is etc., idea from the paper, we have a lot.
> Then how agents sped up, how we used a custom dashboard, fine-tune SLURM interfacing, optimisation for different GPUs, adapting the model code, i.e. attention, snakemake?
> Key as ever is to use some kind of structured workflow and other AI constraints.
>
> What does it mean to work with an ECR in these very LLM-driven workflows?
> Working with Charlotte Holt, PhD student, main role has been reviewing text, flagging inconsistencies, parts that are hard to understand etc.
> In the past would have implemented areas etc. but that is now really something for a machine guided by someone with more domain expertise, at least to be efficient.
> Hard to make sure [the work] pauses to take advice.
> Very helpful for spotting issues, lots of contributions at the ideas level, ideas are what is important.
>
> That might give us something like 30 mins with the last 5 coming back to main themes?
> We could spend some time before the last summary on the how of what I am doing in a bit more detail.
> Could talk about the setup we have for seabbs-bot, seabbs-review-bot, EpiAware package tools, which I think is a really good idea.
> Use of skills to try and not force myself or others to read LLM output.
> Key is trying to read as little LLM text that isn't heavily arranged as possible, and never being a first reviewer on an LLM.
>
> Hmm, we want some kind of aside on mathsandai.org, i.e. AI in maths and how it relates to wider issues?

Later steers:

> No, don't shorten, leave the deck HPRU as is with updated who to etc.
> Opening bullets: we have a first slide for 4 short talks, i.e. this overview as the first.
> Then each subsection has its own bullets and summary.

So the deck is four short talks.
An opening slide lists the four.
Each short talk opens with its own `#` divider and plan slide (title plus bullets, as the HPRU "Talk plan" slide does) and closes with its own summary slide (in the style of the HPRU summary, `.summary-list` with `.sitem` rows).
The HPRU deck is talk one, unchanged apart from who, date and venue; its talk plan and summary become talk one's.

## Decisions taken for the first draft

- Sole author Sam Abbott. Reused HPRU slides keep their content; credit "builds on a talk with Sebastian Funk" on the thank-you slide.
- No everyday-work slides. Sam does not really use agents for everyday tasks such as email, and it is not interesting enough for the talk.
- No extra material on cost, data access or accountability beyond what talk 1 already has.
- Charlotte Holt (GitHub ch-holt) is named, with her GitHub avatar `figures/charlotte-holt.png`. She/her.
- The maths aside rests on the Leiden Declaration on AI and Mathematics (2 June 2026, IMU-endorsed) and the Fields Medallists' statement (September 2026). mathsandai.org did not resolve; mark it `@placeholder` for Sam to confirm.
- chronodist has no NEWS.md. Get the "x, y, z" from its README, DESCRIPTION, R/ code, commit log and issues; mark anything inferred for Sam to confirm.

## Running order

| Talk | Part | File | Minutes |
|---|---|---|---|
| 1. AI agents in infectious disease modelling | HPRU deck, unchanged, with its plan and summary | `_partials/hpru/01`–`08` | ~15 |
| 2. Four projects agents made possible | Plan slide | `_partials/20-plan.qmd` | |
| | chronodist | `_partials/21-chronodist.qmd` | ~4 |
| | BDBV hub, porting between languages | `_partials/22-bdbv-porting.qmd` | ~4 |
| | Fine-tuning a foundation model | `_partials/23-finetune.qmd` | ~4 |
| | EpiAware: package tools and an org of agent-built packages, the structured workflow | `_partials/24-epiaware.qmd` | ~4 |
| | Summary | `_partials/29-summary.qmd` | |
| 3. How I work with agents | Plan slide | `_partials/30-plan.qmd` | |
| | Setup, agents and prompting, in detail | `_partials/31-how-i-work.qmd` | ~8 |
| | Working with an early career researcher | `_partials/32-ecr.qmd` | ~3 |
| | Summary | `_partials/39-summary.qmd` | |
| 4. The bigger picture | Plan slide | `_partials/40-plan.qmd` | |
| | Aside: AI in mathematics | `_partials/41-maths.qmd` | ~2 |
| | Back to the main themes | `_partials/42-themes.qmd` | ~3 |
| | Summary | `_partials/49-summary.qmd` | |

Each talk's author writes its plan and summary files too.
At about 1.5 slides a minute, keep talks 2 to 4 to roughly 35 slides in all; prefer fewer, sparse slides.

Later steer on the fourth example:

> The structured workflow stuff, next bit is EpiAwarePackageTools and EpiAware org work, that is I think the 4th example.

So the structured workflow and agent constraints point is carried by the EpiAware example in talk 2, not by talk 3.
Talk 3 covers seabbs-bot, seabbs-review-bot, skills, hooks and prompting, and links back to EpiAware rather than repeating it.

Later steers:

> Working with early career can be part of the fine-tuning project and its challenges I think?
> Noting these 3 examples are all live work side projects, no direct funding.
> Not possible without extensive LLM usage.
> Should they be?

So the early career researcher slides move into `23-finetune.qmd` and `32-ecr.qmd` leaves the deck.
The talk 2 summary notes that its projects are unfunded side projects made possible by heavy LLM use, and asks whether they should be.
Talk 4 picks the question up.

Later steer: drop the maths and AI aside. Talk 4 is the main themes plus the unfunded side-project question.
