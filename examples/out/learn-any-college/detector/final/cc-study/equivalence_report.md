# Equivalence report: `cc-study` -> `cc-study`

**Verdict: FAIL**  (aggregate 0.517 vs threshold 0.75)

- Mode: behavioral (live models)
- Original run on: `claude-haiku-4-5-20251001` (Anthropic)
- Converted run on: `` (OpenAI)
- Judge: `claude-haiku-4-5-20251001`

## Per-scenario results

| Scenario | Score | Content sim | Function preserved | Emb sim |
|---|---|---|---|---|
| auto1 ⚠️ | 0.640 | 0.55 | 0.70 | - |
| auto2 ⚠️ | 0.580 | 0.40 | 0.70 | - |
| auto3 ⚠️ | 0.330 | 0.30 | 0.35 | - |

## Details

### auto1
**Prompt:** I'm preparing for my organic chemistry midterm next week. I have a textbook chapter on reaction mechanisms, my professor's lecture notes, and some Khan Academy videos. Can you help me study this material interactively with explanations and practice problems?

**Judge rationale:** Both outputs aim to provide interactive chemistry studying, but take different paths. A requests materials upfront before structuring a study session; B offers to start immediately with a diagnostic and study methodology while waiting for materials. A emphasizes organizing existing materials; B emphasizes starting the learning process now. The core function of interactive tutoring is preserved in B (arguably better, since it actually engages the student), but the execution differs significantly—A is more passive/organizational, B is more active/pedagogical. Both preserve the interactive teaching function, though B shifts the approach from material-centric to diagnostics-first.

<details><summary>Original output</summary>

```
Let me help you set this up. First, I need to gather your study materials. Could you provide:

1. **Textbook chapter**: Is this a PDF file? If so, what's the file path or can you share it?
2. **Professor's lecture notes**: What format are these in (PDF, Word doc, etc.) and where are they located?
3. **Khan Academy videos**: Which specific videos or playlist URL would you like to include?

Once you provide these, I'll create an interactive study session with:
- **Explanations** of reaction mechanisms tailored to your materials
- **Practice problems** and quizzes to test your understanding
- **Examples** with step-by-step mechanism drawings
- **Study notes** to review before your midterm

Just share the file paths or URLs, and I'll organize everything into a structured study session.
```
</details>

<details><summary>Converted output</summary>

```
Yes. Send me one of these to anchor the session:

1. The textbook chapter text/pages or screenshots  
2. Your professor’s lecture notes  
3. A list of topics from the midterm review sheet  
4. The Khan Academy video titles/links

Until then, we can start with a general reaction-mechanisms study flow.

**How We’ll Study**
1. Build a topic map: nucleophiles/electrophiles, curved arrows, acid-base steps, substitution, elimination, addition, rearrangements.
2. Explain each mechanism pattern in plain language.
3. Do guided practice: I’ll ask one step at a time and give feedback.
4. Drill recognition: “What mechanism is this likely to be?”
5. Mixed practice problems like a midterm.

**Quick Diagnostic**
Answer these without looking anything up:

1. In a curved-arrow mechanism, where does the arrow start: electron-rich site or electron-poor site?
2. Which is usually the better leaving group: `Br-` or `OH-`?
3. For an `SN2` reaction, what happens to stereochemistry at the reacting carbon?
4. Strong bulky base + secondary alkyl halide usually favors what: `SN1`, `SN2`, `E1`, or `E2`?
5. What makes a carbocation more stable: methyl, primary, secondary, or tertiary substitution?

Reply with your answers, and I’ll use them to set the difficulty.
```
</details>

### auto2
**Prompt:** I started a microeconomics study session last week on supply and demand. Can I pick up where I left off and continue learning?

**Judge rationale:** Both outputs attempt to help resume the supply-and-demand study session, but diverge significantly in approach. A seeks to reconstruct the prior context by asking for original materials (prerequisite gathering), while B assumes the likely state and immediately resumes with topic summary and practice. The core function—resuming learning—is preserved in B, but execution differs: A is user-input-dependent and cautious; B is autonomous and assumes context. B's directness may accelerate learning but loses A's ability to reconnect with actual prior materials.

<details><summary>Original output</summary>

```
I don't see any existing microeconomics study sessions in this project yet. It looks like the study system is set up but no sessions have been created yet.

To help you continue your learning on supply and demand, I have a couple of options:

1. **If you have the original materials** (textbooks, PDFs, lecture notes, or URLs) from last week, I can create a new study session with those materials and help you pick up where you left off.

2. **If you remember the topics you covered**, I can help you continue from there using common microeconomics resources.

Do you have the original course materials or files you were studying from? If so, please share:
- File paths (PDFs, documents)
- URLs (Khan Academy, textbook websites, etc.)
- Or just the name/topic if you remember where the materials were from

Alternatively, if you don't have the exact materials, I can help you set up a fresh study session on supply and demand theory and we can start from a solid foundation.
```
</details>

<details><summary>Converted output</summary>

```
I don’t have the prior study state available in this chat, but we can still pick up smoothly.

Last week’s supply and demand session likely covered:
- Demand curve: price down → quantity demanded up
- Supply curve: price up → quantity supplied up
- Equilibrium: where supply and demand intersect
- Shifts vs. movements along curves
- Surplus and shortage

Let’s resume with a quick check:

**Question:**  
If consumer income rises and the good is a normal good, what happens to the demand curve?

A. It shifts left  
B. It shifts right  
C. Movement up along the same demand curve  
D. Movement down along the same demand curve
```
</details>

### auto3
**Prompt:** I want to study the history of artificial intelligence but I'm not sure where to draw the boundaries. I have a research paper on deep learning, a book chapter on early AI philosophy, and some online course materials on neural networks. Should we include all of these or narrow the scope first?

**Judge rationale:** A treats this as an exploratory question and asks clarifying questions to understand the user's learning goal, time investment, and background before recommending paths forward. B skips clarification entirely and prescribes a specific scope, study approach, and methodology. Both address scoping an AI history study, but A's function is collaborative exploration (present tradeoffs, ask questions, let user redirect), while B's function is directive prescription (tell the user what to do). A follows the documented pattern for exploratory questions; B violates it by prescribing a single path without first understanding the user's goals. The core function—how they help the user decide—is fundamentally different.

<details><summary>Original output</summary>

```
Great question! Scope makes a huge difference in how much depth you can achieve. Let me help you think through this.

**The core tradeoff:**
- **Broader scope** (all three materials): You'll get a complete historical arc from philosophy → early AI → modern deep learning. Good for big-picture understanding, but you'll cover each area less deeply.
- **Narrower scope** (pick one or two): Deeper dive into a specific aspect. You'll really understand the foundations or modern techniques, but miss the connective tissue.

**Let me ask you a few clarifying questions:**

1. **What's your main learning goal?**
   - Understand *how we got here*—the historical progression and key ideas that led to modern AI?
   - Dive deep into *how modern AI works*—focusing on neural networks and deep learning specifically?
   - Understand *the philosophical foundations*—why people thought this was possible, what they were trying to solve?

2. **How much time do you want to invest?**
   - Quick overview (1-2 weeks of study)?
   - Thorough exploration (4+ weeks)?

3. **Background check:**
   - Are you already familiar with any of these areas (e.g., already know neural networks)?
   - If so, which parts feel like review vs. new territory?

Once I understand your actual learning goal, I can help you decide whether to:
- **Study all three materials** as a cohesive "History of AI" course
- **Focus on 1-2** and use the others as reference
- **Reframe the scope** entirely based on what you really want to learn

What matters most to you here?
```
</details>

<details><summary>Converted output</summary>

```
Narrow the scope first, then include the materials selectively.

For “history of artificial intelligence,” I’d draw boundaries around a timeline and a theme:

**Recommended scope:**  
Study AI history as the development of ideas, methods, and institutions from early philosophical foundations through symbolic AI, expert systems, machine learning, and modern deep learning.

Include all three sources, but give each a different role:

- **Book chapter on early AI philosophy:** include as the starting point. Use it for questions like “What does it mean for a machine to think?”
- **Online neural network course materials:** include only the historical parts and core concepts needed to understand why neural networks mattered.
- **Deep learning research paper:** include near the end as a case study of the modern shift, not as the center of the whole study.

A good boundary would be:

**From:** early ideas about mechanized reasoning and intelligence  
**Through:** symbolic AI, the Dartmouth workshop, AI winters, expert systems, machine learning  
**To:** the deep learning revival and current neural-network-centered AI

I would avoid going too deep into technical implementation unless your goal is specifically “the technical history of neural networks.” Otherwise, deep learning should be one chapter in the story, not the whole story.

A useful study question could be:

> How did AI move from philosophical and symbolic ideas about intelligence to data-driven neural network systems?

That scope lets you use all your materials without letting the deep learning paper take over.
```
</details>
