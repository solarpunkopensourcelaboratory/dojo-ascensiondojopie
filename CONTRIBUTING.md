# 🌱 Contributing to Dojo Ascension

Welcome, fellow cultivator of code and community. Whether you're a beginner learning Python or an experienced developer, your contributions help grow this learning ecosystem.

**Dojo Ascension v5.0** is built on the belief that code is not syntax—it's a framework for thinking about systems. We welcome contributions that expand the curriculum, improve the engine, and strengthen the community.

The planned next product direction is **The Stagecraft Code Dojo**, a
browser-first theatre-workflow learning RPG. The Git Time-Chronicle concept is
parked in [BACKLOG_GIT_CHRONICLE.md](BACKLOG_GIT_CHRONICLE.md); it is not part
of the active work.

---

## 🎯 How You Can Contribute

### 1. **Add a Mission** (Easiest!)

Non-programmers and subject-matter experts are welcome here. If you understand a concept deeply—whether it's Git, web scraping, data analysis, genealogy research, or journalism—you can contribute a mission.

**Mission writers do NOT need to know Python.** You only need to:
- Understand your topic
- Write it clearly
- Follow the JSON mission format (see below)
- Test it locally (one command)

### 2. **Improve Existing Missions**

- Fix typos, clarify explanations
- Add hints or better analogies
- Adjust honor rewards based on difficulty
- Propose reflective questions

### 3. **Code Contributions**

- Bug fixes
- Performance improvements
- New features (e.g., offline mode, dashboard enhancements)
- Testing and quality assurance

### 4. **Documentation & Translation**

- Improve README, guides, examples
- Translate missions into other languages
- Create video walkthroughs
- Write blog posts about the Dojo philosophy

---

## 📝 How to Add a Mission

### The Mission JSON Format

The canonical terminal client is `dojo_classroom.py`. Individual mission files
(`missions/missionNN.json`) are the source records; `missions/missions.json`
is the canonical index and must contain exact copies of all individual records.
When adding or changing a mission, update both locations and run the validator.

#### Required v1 Flat Keys

Every v1 mission uses these exact keys:

| Key | Type | Purpose |
|-----|------|---------|
| `id` | string | Stable identifier; do not change after release. |
| `number` | integer | Curriculum sequence number. |
| `title` | string | Short mission title. |
| `skill` | string | Competency tracked by the client. |
| `tag` | string | Topic label. |
| `philosophy` | string | Cross-disciplinary anchor. |
| `economics` | string | Resource, infrastructure, or governance connection. |
| `techconcept` | string | Technical concept explanation. |
| `lesson` | string | Learner-facing lesson text. |
| `challenge` | string | Prompt to answer. |
| `hint` | string | Hint text. |
| `answer` | string or non-empty list of strings | Accepted answer or alternatives. |
| `answertype` | `exact` or `contains` | Case-insensitive answer matching mode. |
| `honorreward` | integer | Honor for first completion. |
| `bonusfirsttry` | integer | Additional honor for first-attempt success. |

#### Complete v1 Example

```json
{
  "id": "git_remote_collaboration",
  "number": 11,
  "title": "Remote Collaboration with Git",
  "skill": "git",
  "tag": "Git",
  "philosophy": "Collaboration depends on shared, visible work.",
  "economics": "A shared repository reduces duplicated effort.",
  "techconcept": "Git remotes identify repositories hosted elsewhere.",
  "lesson": "A remote lets collaborators exchange committed work.",
  "challenge": "Name the command used to clone a repository.",
  "hint": "It begins with the version-control tool's name.",
  "answer": ["git clone"],
  "answertype": "contains",
  "honorreward": 20,
  "bonusfirsttry": 5
}
```

The future browser client may add optional v2 extensions such as
`schema_version`, Four-Stage scaffolding metadata, bilingual/i18n-ready strings,
an optional Uta Hagen prompt toggle, and sponsor attribution credit. These are
not part of the current v1 contract or required by the terminal client; do not
rename or remove v1 keys when adding future metadata.

---

## ✍️ Writing Your Mission

### Philosophy Anchor (the heart of the mission)

Connect the code to something meaningful. Examples:
- **Martial Arts**: Wu Wei (effortlessness), Jeet Kune Do (efficiency), BJJ (collaboration)
- **History/Politics**: Estonia's e-governance, Cornel West's justice, activism and accountability
- **Theatre**: Uta Hagen's acting techniques, roles and characters, improvisation
- **Economics**: Resource scarcity, infrastructure, markets, supply chains
- **Your field**: Journalism, genealogy, biology, music, climate science—bring your expertise

**Why?** Learners remember code better when it connects to ideas they already care about.

### Economics Parallel

How does this concept relate to real-world resource management or infrastructure? Examples:
- **Variables** → "Resources are scarce; memory allocation prevents inflation"
- **Git Commits** → "Ledgers hold institutions accountable; immutability prevents corruption"
- **Functions** → "Factories take raw inputs and produce finished goods; reuse prevents waste"
- **APIs** → "Open data democratizes power; closed APIs create monopolies"

**Why?** This frames code as part of larger systems—not isolated syntax.

### Technical Concept

Keep it simple. Use plain language. If you use code examples, make them brief. Don't assume learners know advanced topics yet.

### Challenge

Write a clear, unambiguous prompt. Can be:
- A question: `"What keyword is used to define a function?"`
- An instruction: `"Write a print() statement that outputs your name."`
- A scenario: `"You are a Git maintainer. What command isolates your experimental branch?"`

### Answer

Keep it short. The engine checks for **substring match** (case-insensitive). So:
- `"answer": "def"` matches "def", "DEF", "def is the keyword", "define using def"
- `"answer": "git clone"` matches "git clone", "git clone my-repo", "GIT CLONE"

If the answer needs to be exact (e.g., `seed = 42`), note that in the challenge itself: *"Write exactly this..."*

### Hint

Optional but powerful. Hints appear after 3 failed attempts. They should:
- Point toward the concept, not give the answer
- Examples:
  - Challenge: "What does JSON stand for?"  Hint: "Think of the initials: J_S_O_N"
  - Challenge: "Create a list with 3 numbers"  Hint: "Use square brackets: [1, 2, 3]"

---

## 🧪 Testing Your Mission Locally

1. **Edit both mission files** — Add the record to `missions/missionNN.json`
   and an identical record to the `"missions"` array in `missions/missions.json`.

### Shared Workstation Reminder

If you are testing on a shared workstation, give each person their own data directory so progress files do not collide:

```powershell
$env:DOJO_DATA_DIR = "$HOME\.dojo-ascension\your-name"
python dojo_classroom.py
```

If you use GitHub Desktop, keep each account's clone in a separate folder and sign in with the intended account before pushing.

2. **Validate your missions:**
   ```bash
   python validate_missions.py
   ```

3. **Run the Dojo:**
   ```bash
   python dojo_classroom.py
   ```

3. **Navigate to your mission:**
   - Choose option 2 (Choose Specific Mission)
   - Enter your mission number (e.g., 11)

4. **Test the challenge:**
   - Try the correct answer
   - Try wrong answers and verify the error message
   - Verify the hint appears after 3 failed attempts

5. **Check the save file:**
   ```bash
   cat ~/.dojo_save.json
   ```
   - Confirm your mission ID appears in `"completed"`
   - Confirm honor points were awarded

---

## 🤝 Proposing a Mission Pack

Want to create a whole collection? Examples:

**Journalism Pack** (`missions_journalism.json`)
- Web scraping basics
- Data validation
- Ethical APIs
- Fact-checking with code

**Genealogy Pack** (`missions_genealogy.json`)
- JSON for family trees
- CSV parsing
- Recursive algorithms (descendants)
- Data privacy & consent

**Governance Pack** (`missions_governance.json`)
- Public data APIs
- Open-source contribution workflows
- Policy simulation in code
- Transparency through logs

To propose a pack:
1. Open an issue with the title: `Pack Proposal: [Your Pack Name]`
2. List the missions you want to write
3. Describe why this domain matters to learners
4. We'll discuss scope and integration

---

## 🎯 Contribution Workflow

### Fork & Clone

```bash
git clone https://github.com/YOUR-USERNAME/dojo-ascension.git
cd dojo-ascension
```

### Create a Branch

```bash
git checkout -b feature/add-mission-webscraping
# Or for a mission pack:
git checkout -b feature/pack-journalism
```

### Make Your Changes

- Edit the individual mission JSON and the canonical `missions/missions.json` index
- Test locally
- Update README if needed

### Commit

```bash
git commit -m "feat: add webscraping mission

- New mission: Web Scraping 101 (BeautifulSoup basics)
- Covers: HTML parsing, API requests, ethical considerations
- Skill: architecture (python+web)
- Honor: 25 points

Tested locally and verified save/load works correctly."
```

### Push & Open PR

```bash
git push origin feature/add-mission-webscraping
```

Then open a PR on GitHub. Use this template:

```markdown
## What This PR Adds

[Brief description of your mission(s)]

## Missions Included

- [ ] Mission 11: Web Scraping 101
- (Add more with checkboxes)

## Testing

- [x] Tested locally with `python dojo_classroom.py`
- [x] Verified mission appears in menu
- [x] Verified correct answer is accepted
- [x] Verified save file updates
- [x] Verified hint system works (if applicable)

## Links

- Related issue (if any): #XX
- Philosophy reference: [Your source]
- Economic parallel: [Your source]
```

---

## 🧠 Tips for Great Missions

### 1. **Test Rigorously**
- Does the engine parse your JSON?
- Does the challenge make sense?
- Are there edge cases in the answer checking?

### 2. **Honor Difficulty**
- Simple recall (definitions): 15-20 honor
- Application (write code): 20-25 honor
- Analysis (explain why): 25-30 honor
- Reflection (systems thinking): 30-35 honor

### 3. **Connect Broadly**
Don't assume learners know much about your field. Explain why it matters:
- "Genealogy teaches..." → relates to variables and data lineage
- "Journalism teaches..." → relates to Git history and accountability
- "Martial arts teaches..." → relates to efficiency and discipline in code

### 4. **Avoid Gatekeeping**
- Don't assume advanced knowledge
- Provide context in `techconcept`
- Make hints genuinely helpful
- Remember: your learner might be 14 or 74, from any background

### 5. **Be Precise with Answers**
- Substring matching is flexible (good for "contains" checks)
- For exact matches, note it in the challenge: *"Write exactly..."*
- Test with whitespace variations: `seed = 42`, `seed=42`, `seed = 42 `

---

## 🎓 Philosophy & Tone

This project values:
- **Clarity over jargon** — Explain hard concepts in plain language
- **Breadth over depth** — Touch many disciplines, not just CS
- **Practice over perfection** — Celebrate returning, not just winning
- **Community over ego** — Assume good intent, offer constructive feedback

When writing a mission, ask yourself:
- *Does this connect to something real?*
- *Could a non-programmer understand the analogy?*
- *Does this teach mastery, not just answers?*
- *Would I want to learn from this?*

---

## 🐛 Reporting Issues

Found a bug or have feedback? Open an issue:

1. **For mission content:** "Mission X has unclear wording" → Suggest improvement
2. **For the engine:** "Save/load fails on Windows" → Provide error message & environment
3. **For docs:** "README doesn't mention X" → Suggest what should be added

### Good Issue Title
- ✅ "Mission 3 answer validation too strict"
- ✅ "dojo_classroom.py fails if ~/.dojo_save.json corrupted"
- ❌ "bug" or "help"

---

## 🙏 Code of Conduct

We're building a learning community. Be kind:
- **Assume good intent** in reviews and feedback
- **Ask questions** instead of making demands
- **Celebrate learning**, not just expertise
- **Welcome all backgrounds** — your unique perspective is valuable

---

## 📚 Resources

- **Python Learning:** [Official Python Docs](https://docs.python.org/)
- **Git Learning:** [Git Book](https://git-scm.com/book)
- **Philosophy References:**
  - Bruce Lee on efficiency: *"Absorb what is useful..."*
  - Cornel West on justice: *"Justice is what love looks like in public"*
  - Uta Hagen on acting: *"Nine Questions"* (foundation of reflection journal)
- **Educational Design:** See `README.md` for pedagogical model

---

## 🚀 Ready to Contribute?

1. Pick a topic you know and care about
2. Write your mission following the JSON format
3. Test it locally
4. Open a PR with a clear description
5. Engage with feedback
6. Merge and celebrate! 🎉

**Questions?** Open an issue, start a discussion, or reach out to maintainers.

**Let us never stop learning from Galileo.** — SolarPunk HackNet
