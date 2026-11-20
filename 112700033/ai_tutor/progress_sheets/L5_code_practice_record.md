# Code Practice Record

**Name:** ____________________
**Date:** 2026-11-20
**Topic:** MIT 6.0001 Lecture 5 — Tuples, Lists, Aliasing, Mutability, Cloning

---

## 1. Today's Challenge

**Core concept from today's OCW lecture:**

Lists are mutable and names/containers hold arrows (references) to objects, so aliasing can cause unintended side effects. Clone a list whenever a saved state must not change later, and never mutate a list while iterating over it by index.

⸻

**AI-generated coding challenge title:**

Playlist Editor with Undo (Medium) — [`practice_questions/lec5_code.py`](../../practice_questions/lec5_code.py)

⸻⸻

---

## 2. My Initial Approach — Before AI Help

**My approach:**

Deep copy the playlist at the start and put it in `history`. Use a `while` loop that checks the playlist and `ops` are within length 0–100, with an index `i` stepping through `ops`, and use `match`/`case` to handle each operation:
- **add:** append the song.
- **remove_all:** build a new list with everything except the song to remove.
- **swap:** skip if `i == j`, otherwise swap using a `temp` variable.
- **undo:** delete the `undo` and the previous operation from `ops`, then recalibrate `i` so it points at the right op.

At the end of each iteration, append the modified playlist to `history`, increment `i`, and finally return `history`.

⸻⸻⸻

---

## 3. AI Tutor Help

**Did you ask the AI Tutor for help?**

☐ No — I solved it independently
☑ Yes — I received one or more hints

**The most useful hint/question from AI was:**

Two op sequences, `add B, add C, add D, undo, undo` and `add B, undo, add C, add D, undo`, reach their last undo with the **same** `i` and the **same** `undo_count`, but must restore **different** playlists (`["A","B"]` vs `["A","C"]`). So no formula on `i` and `undo_count` can ever find the right undo target.

⸻

**It helped me realize that:**

Undo needs a memory of the actual playlist states that are still undoable (a stack: push a clone on every edit, pop on undo). It can't be calculated from counters or positions in `history`, because `history` records everything that happened, including the results of earlier undos.

⸻

---

## 4. My Revision

**Did you change your approach or code after interacting with AI?**

☐ No
☑ Yes

**What did you change, and why?**

- **Removed the size-check `while` loop and the `try/except`.** The constraints describe valid input, and my loop condition was never true, so the loop never ran. The broad `except` also hid the real `IndexError` behind a misleading "size 0~100" message.
- **Stopped deleting from `ops`.** It changed the caller's list, and deleting while stepping through by index made the loop skip the swap in Example 3. That's the same skipping bug as removing from a list inside `for e in L`.
- **Fixed `history`'s first snapshot.** `[cur_pList]` put an *arrow* to my working list into `history`, so every `add`/`swap` also changed `history[0]`. Changed to `[[x for x in cur_pList]]`, a list containing a *clone*.
- **Replaced the `undo_count` formula with a `track_temp` stack.** Every edit pushes a clone of the new playlist. Undo pops the top and restores a copy of the new top. `len(track_temp) == 1` (only the original left) means there is nothing to undo.
- **A no-op undo no longer `return`s a string.** It leaves the playlist unchanged, records a snapshot, and continues.
- Fixed the loop bound from `i <= len(ops)` to `i < len(ops)` (it caused `list index out of range`).

⸻⸻⸻

---

## 5. Verification

**My final program:**

☑ Passed the provided examples
☑ Passed additional edge cases
☐ Still has unresolved problems

> 11 / 11 tutor test cases (3 examples + 8 edge cases) and 3,000 / 3,000 random operation sequences checked against a reference solution. The caller's playlist is never modified, and every snapshot is a separate list.

**One edge case I tested:**

**Input:** `playlist = ["A"]`, `ops = [("undo",), ("add", "B"), ("undo",)]`

**Expected output:** `[["A"], ["A"], ["A", "B"], ["A"]]`

**Actual output:** `[["A"], ["A"], ["A", "B"], ["A"]]` ✅
(An earlier version gave `[["A"], ["A"], ["A", "B"], ["A", "B"]]`: my old check `ops[0][0] == "undo"` skipped *every* undo whenever the first op was an undo.)

---

## 6. One-Minute Reflection

**What idea from the OCW lecture did you transfer to this new problem?**

A container stores arrows to objects, so I cloned the list everywhere a saved state must not change later: the caller's playlist, each `history` snapshot, each `track_temp` entry, and the state restored on undo. I also avoided mutating a list while iterating over it by index: `remove_all` builds a new list instead of removing in a loop.

⸻

**One thing I understand better now:**

Rebinding vs. mutating. `remove_all` *rebinds* `cur_pList` to a new list, which is why it "unfroze" the aliased `history[0]`, while `add` and `swap` *mutate* the same list and changed it. I also learned that a list used with `append`/`pop` works as a stack, which is the standard way to implement undo.

⸻

**One thing I am still unsure about:**

Whether `copy.deepcopy` was actually needed in my solution. The playlist only holds strings (immutable), so a plain clone like `[x for x in cur_pList]` might be just as safe. When exactly does a shallow clone stop being enough?

⸻
