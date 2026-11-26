# Project Plan - Team F
Required deliverable, written in Chapter 11 and updated as things change.
Keep it to this one page.

In Chapter 11, copy your team's `[Team plan]` issue (in `practice-pr`) into
this file:

| `[Team plan]` issue | This file |
|---|---|
| Topic | 1. The tool - One sentence |
| Track | 1. The tool - Track |
| Input / Process / Output | 2. Scope |
| Libraries (whitelist only) | 3. Open source we plan to use |
| Roles | 4. Team and roles |

## 1. The tool

- **Name**: Student Server Status Tracker
- **One sentence**: A simple Python tool that reads server information from a CSV file and filters the servers that are currently online and located in the Asia region.
- **Category**: data processing
- **Track**: A only
  - A = required for every team: a small tool built with whitelist libraries (fill the two blanks)
  - B = challenge, optional: Track A plus one extension of your own tool

## 2. Scope - input, one processing step, output

| | Our project |
|---|---|
| **Input** | servers.csv containing name, region, status, and CPU usage |
| **Processing step** | Filter only the servers that are online and in the asia region |
| **Output** | Display a clean formatted table of the filtered servers in the terminal |

**Definition of done**: one run command, one input, one output result.
Anything beyond that is track B, not the baseline.

## 3. Open source we plan to use

| Library | Why we need it | On the whitelist? |
|---|---|---|
| pandas | Reads server data from a CSV file and filters by status and region | yes |
| rich | Displays the filtered server information in a clear, formatted table in the terminal | yes |

One row for each library. For example: `| pandas | reads servers.csv | yes |`

Libraries not covered in class have a recipe card - read it before you add one.

## 4. Team and roles

Write GitHub usernames (for example @gildong-hong). In a team of two or three,
one person can take two roles. Roles can rotate later. If roles change, update
this table.

| Role | Who |
|---|---|
| PM | @23120201-sabuj |
| Developer | @23120202-ctrl |
| Documentation | @lama-trust |
| Reviewer | @23120201-sabuj |

## 5. Schedule

| Chapter | What we finish |
|---|---|
| 11 | Repository set up, plan written, 3 issues opened, first feature branch |
| 12 | Core feature works end to end (the two blanks are filled) |
| 13 | Peer review, error handling, documentation complete, tests pass |
| Final submission | Final tag, "My contribution" written, peer evaluation done |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| \<e.g. our input file has empty cells or extra columns\> | \<e.g. shrink to one column and validate it\> |