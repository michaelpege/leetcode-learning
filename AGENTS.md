# AGENTS.md — LeetCode Practice Repository Guide

This document defines the conventions, folder structure, and quality standards for AI agents working in this LeetCode practice repository. Follow these instructions whenever adding, updating, or explaining a LeetCode problem.

---

## 1. Repository Structure

```text
leetcode/
├── AGENTS.md                         # This guide (agent instructions & standards)
├── README.md                         # Repository overview & problem index table
├── .gitignore
└── problems/
    └── <NNNN>-<difficulty>-<slug>/   # One folder per LeetCode problem
        ├── README.md                 # Problem statement, examples, constraints & notes
        ├── solution.<ext>            # Clean, runnable solution with local test cases
        └── explanation.html          # Self-contained interactive HTML logic artifact
```

---

## 2. Folder & File Naming Convention

Every problem MUST live inside `problems/` and use the following folder name format:

```text
<number>-<difficulty>-<kebab-case-title>
```

### Rules
- **`<number>`**: 4-digit zero-padded LeetCode problem number (e.g., `0001`, `0042`, `1201`). Padding ensures folders sort numerically in every file explorer.
- **`<difficulty>`**: Lowercase difficulty tag: `easy`, `medium`, or `hard`.
- **`<kebab-case-title>`**: Lowercase title with words separated by hyphens, matching LeetCode's URL slug (e.g., `two-sum`, `ugly-number-iii`).

### Examples
- `problems/0001-easy-two-sum/`
- `problems/0042-hard-trapping-rain-water/`
- `problems/1201-medium-ugly-number-iii/`

### Required Files Inside Each Problem Folder
1. **`README.md`**:
   - Problem title, number, difficulty badge, and direct LeetCode URL.
   - Concise problem description, examples, and constraints.
   - Summary of approaches implemented, time/space complexity, and a link to `explanation.html`.
2. **`solution.<ext>`** (default: `solution.py` unless the user specifies another language):
   - Clean, idiomatic implementation matching LeetCode's method signature.
   - Brief inline comments explaining non-obvious steps or invariants.
   - A `if __name__ == "__main__":` (or equivalent) test block verifying all official examples plus edge cases.
   - If multiple approaches are implemented, keep them clearly labeled (e.g., `SolutionBinarySearch`, `SolutionMath`, or separate files like `solution_approach1.py`).
3. **`explanation.html`**:
   - A single, self-contained HTML artifact explaining the intuition, logic, and mechanics of the solution(s). See Section 3 for detailed authoring standards.

---

## 3. How to Write the HTML Explanation Artifact (`explanation.html`)

The HTML artifact is the centerpiece of learning in this repository. It should turn an abstract algorithm into something **visual, intuitive, and interactive** so that opening `explanation.html` in any browser immediately builds deep understanding.

### 3.1 Technical Requirements
- **100% Self-Contained**: All HTML, CSS, and JavaScript MUST live inside a single `explanation.html` file. Do NOT depend on external CDN scripts, external CSS frameworks, or local image files so it works reliably offline via `file://`.
- **Zero Build Step**: Must open cleanly directly in Chrome/Edge/Firefox with no server required.
- **Responsive & Accessible**: Clean layout on both desktop and narrower screens, readable font sizes, high contrast, and keyboard/button controls that work smoothly.

### 3.2 Tabbed Information Architecture & Pedagogical Sections
To keep the main logic walkthrough **concise and direct** without leaving jargon unexplained, structure `explanation.html` using a **clean tabbed layout** (with inline hover/click popovers for quick definitions):

- **Tab 1: Walkthrough & Simulator** *(concise, direct core explanation)*
  1. **Header & Problem Snapshot**: Problem number, title, difficulty badge (`Easy` / `Medium` / `Hard`), approach name, LeetCode link, and key constraints.
  2. **Intuition — Why Naive Fails & The Core "Aha!"**: Explain why brute force hits TLE/MLE using the actual constraints, paired with a quick **FYI hint box** (e.g., *"FYI: 1 second ≈ 10⁷–10⁸ simple operations in Python / 10⁸–10⁹ in C++, so 10⁹ steps → TLE"*). State the key observation clearly.
  3. **Visual Concept Breakdown**: Inline SVG diagrams or structured cards (e.g., Venn diagram, pointer diagram, DP table) plus a concise correctness proof callout for subtle invariants.
  4. **Interactive Step-by-Step Simulator**:
     - Preset buttons (official examples + 1 stress/edge case) and custom input fields.
     - Playback controls (`Reset`, `Prev`, `Next`, `Auto Play / Pause`).
     - Live state visualization + plain-English decision explanation + clickable Iteration Trace Table.
  5. **Annotated Code, Pitfalls & Complexity**: Syntax-styled solution code, a concise **"Watch Out / Pitfalls"** section, and **Time / Space Complexity** cards explaining each Big-O factor.

- **Tab 2: Language & Stdlib Deep Dive** *(whenever the solution uses built-in libraries/modules)*
  - Explain every standard-library function or data structure used (e.g., `math.lcm`, `bisect.bisect_left`, `heapq`, `collections.deque`, `functools.lru_cache`).
  - Cover *what* it does, *why* it fits this problem, time/space behavior (e.g., lazy `range` uses $O(1)$ memory), and any subtle edge cases or Python version requirements.

- **Tab 3: Concepts & Glossary** *(dedicated terminology reference)*
  - Define every algorithmic, mathematical, or competitive-programming term referenced in Tab 1 (e.g., *monotonicity*, *staircase function*, *plateau*, *ops/sec TLE heuristic*, *lower-bound binary search*, *Inclusion-Exclusion*).
  - In Tab 1, highlight these terms as **interactive inline chips/popovers** (click or hover for an instant 1–2 sentence definition without losing your place, with an option to jump to the full Glossary tab).

### 3.3 Visual & Design Guidelines — Swiss Minimal / Linear
All `explanation.html` artifacts MUST follow the **Swiss Minimal / Linear** design system with a built-in **Light / Dark mode toggle** (persisted via `localStorage` and defaulting to `prefers-color-scheme`):

- **Aesthetic**: Pure monochrome hierarchy, razor-sharp `1px` borders, zero decorative gradients, generous breathing room, crisp `8–10px` radii, and a single surgical primary accent (`#2563eb` light / `#60a5fa` dark).
- **Light Mode Tokens**:
  - Background `#ffffff`, Surface `#ffffff`, Secondary Surface / Code `#f7f8fa`, Border `#e4e7ec`, Text `#101828`, Muted `#667085`, Primary Accent `#2563eb`, Valid/Green `#059669`, Warning/Amber `#d97706`, Invalid/Red `#dc2626`.
- **Dark Mode Tokens**:
  - Background `#09090b`, Surface `#111114`, Secondary Surface `#18181c`, Code `#0d0d10`, Border `#27272e`, Text `#f4f4f5`, Muted `#8e8e98`, Primary Accent `#60a5fa`, Valid/Green `#34d399`, Warning/Amber `#fbbf24`, Invalid/Red `#f87171`.
- **Typography**: Clean system sans-serif (`-apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif`) with tight negative heading tracking (`-0.025em` to `-0.03em`), paired with monospace (`font-variant-numeric: tabular-nums`) for code, formulas, metrics, and trace tables.
- **Theme-Aware Diagrams**: Inline SVGs MUST reference CSS custom properties (e.g., `var(--border)`, `var(--muted)`, `var(--accent)`, `var(--ok)`) so they remain high-contrast in both Light and Dark modes.
- **Scannability**: Avoid walls of text; use crisp bordered cards, underlined/pill tabs, inline popovers, and semantic color accents consistently (`lo`, `mid`, `hi`, valid/invalid).

### 3.4 Interactive Simulation Visualization Standards
Every simulator should pair its step-by-step trace table with a **live, algorithm-native visual** (not just text logs):

- **Choose the Right Visual Metaphor**:
  - **DP / Memoization / Backtracking**: Live SVG **state-transition graph (DAG)** showing nodes (`f(i)`), active call-stack highlights, curved/straight transition edges, **Cache Hit** highlights (amber dashed), and a final **optimal-path highlight** once the root finishes.
  - **Pyramids / Grids / Flow DP**: Live SVG **pyramid or 2D grid** with proportional fill bars, active overflow/propagation arrows labeled with transferred amounts, and a distinct badge on the queried target cell.
  - **Heaps / Priority Queues / Sliding Windows**: Live **frontier chips** (with root/min highlighted), candidate accept/skip cards, and extracted output sequence.
  - **Binary Search / Math**: Live **search-interval bar** (`lo`, `mid`, `hi`) and zoomed number-line / staircase view.
- **Show Enough Depth by Default**: Pick default presets and static breakdown diagrams with enough depth (e.g., **4 levels** for pyramids/trees, or a case with at least one duplicate collision / cache hit / greedy trap) so non-trivial behavior is immediately visible on load.
- **Make Visuals Interactive & Responsive**:
  - Support `Reset`, `Prev`, `Next`, `Auto Play / Pause`, and `Final Step` controls, plus clicking trace rows or graph nodes to jump directly to that step.
  - Wrap wide SVG graphs/pyramids in a horizontally scrollable container (`overflow-x: auto`) and gracefully truncate/window the SVG for huge stress-test presets (e.g., `n = 1690` or `row = 33`) while still computing the exact full result and trace.

---

## 4. Workflow Checklist for Adding a New Problem

When asked to add a new LeetCode problem:

1. **Create the folder** at `problems/<NNNN>-<difficulty>-<slug>/`.
2. **Write `README.md`** inside the problem folder with description, examples, constraints, and links.
3. **Write `solution.<ext>`** and **run it locally** to verify all examples and edge cases pass.
4. **Create `explanation.html`** following Section 3 (including the live simulation visualization in Section 3.4), making sure any interactive JS logic is bug-free and handles edge cases gracefully (including large integers via `BigInt` in JS when numbers can exceed `Number.MAX_SAFE_INTEGER`).
5. **Update the root `README.md`** problem index table with the new problem, difficulty, approach, and relative links to the solution and HTML artifact (keep the table sorted numerically by problem number).

---

## 5. Continuous Improvement — Updating `AGENTS.md` on User Tweaks

Whenever the user asks to tweak a visualization, layout, default depth/preset, folder convention, code style, or explanation pattern during a session:

1. Apply the requested tweak to the current problem first.
2. **Proactively ask the user** whether they want that tweak codified into `AGENTS.md` (either as a new rule or by updating an existing entry) so all future LeetCode problems follow it automatically.
3. If the user confirms, update `AGENTS.md` cleanly and keep instructions concise and non-redundant.
