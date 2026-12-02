Battery Pack
================

This map pack is a curated collection of classic UMS games- the best ever created for StarCraft: Brood War.

The 60 maps selected so far can be viewed here: [battery_pack.md](battery_pack.md)

# Map Selection Goals

- Games should be top examples of their genre that remained popular for at least several years
- Games should have depth: replayability, competitive play, clans and the like are all positives
- This pack targets games prominent between release to 2009: few selected maps were first seen later
- Versions selected should represent the mainline path; what returning players would expect to see
- Maps should allow as many players as possible, after accounting for a game's constraints
- Any maps that had notable bugs, evidence of rigging, secrets, or clear imbalances were discarded
- Any maps that lacked sufficiently widespread proliferation were ignored
- The first seen map meeting all criteria with no apparent issues was selected for the pack

# Selection Process

I manually compiled a list of several dozen games from memory, then sought out every thread online that I could find discussing UMS games and added any that weren't already on my list. As games were repeatedly mentioned, I bumped them upward until I felt there was a reasonable sampling of each genre. This led to about 120 games, from which I took the top half. Next, I built automated tools to help with my analyses:

- First, I wrote `evaluate_maps.py` to query scmscx.com, identify maps matching given strings, and rank them
- Output from this tool is logged in `fetch_logs.md` as a resource to others
- Next, I built `phylogeny.py` to compare various versions of a map and build the likely tree
- The phylogeny images generated can be viewed here: https://imgur.com/a/N8hmo6K

The first tool allows simply querying `Evolves` to display a list of the most widespread versions of the game ever created. Some deduplication code is necessary to handle timezone issues, after which the majority of maps fall short of 5 or 10 unique uploads and were filtered out. For games with sufficiently complex histories, creating a phylogeny is necessary in order to identify each map's ancestry and trace the most popular branches through the years. This usually allowed a single crux version to be identified which had the most longterm influence.

# Future Plans

- Release another version of the map pack with ~20 more games
- Upset a lot of community members because I left out their favorite game
- Release a third version with ~20 more games, targeting exactly 100 total
- Standardize map descriptions to describe gameplay, suggested number of players, runtime, and authors
- Minimal updates to maps as needed: bugfixes, hyper triggers, version merges, modernization, etc.

# Acknowledgements

**ayylmao** for creating https://scmscx.com which made this possible, and to contributors who shared their archives

**tec27**, **2Pacalypse-**, and others for more than a decade of effort dilligently crafting the future of Brood War

**ESR**, for writing *[The Cathedral and the Bazaar](http://www.catb.org/~esr/writings/cathedral-bazaar/cathedral-bazaar/index.html#catbmain)* which explains how all of this is supposed to work

**Jeff Strain**, for building StarEdit, fighting for its public release, and accelerating user content by decades
