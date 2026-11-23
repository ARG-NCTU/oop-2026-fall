# Learning Record

**Topic:** MIT 6.0001 Lecture 9 — Python Classes and Inheritance　　**Date:** 2026-11-23

---

## ① Check My Understanding

**Questions completed:** 5 / 5

**Answers revised after AI hints:** 0 / 5

> All five answers were correct on the first try.
> In Q3 I knew that `self.count = ...` makes a separate `count` for each rabbit, but I had forgotten how to keep one shared count.

---

## ② My Misconception

**Before:** I thought…

I did not get an answer wrong this time, but I had a gap: I knew that `self.count = self.count + 1` does not update the shared class variable, but I had forgotten how to write it so that all objects share one count.

⸻

**Now:** I understand…

- Assigning through `self` creates or updates an attribute on **that object**. To update the shared variable, I have to name the class: `Rabbit.count = Rabbit.count + 1`.
- Reading through `self` still works, because Python looks in the object first and then in its class.
- `self.names.append(name)` is different: it changes the shared list itself and does not reassign anything, so all objects see the change.

⸻

---

## ③ Challenge the AI

**One AI-generated question I challenged:**

Q5: `Cat` inherits from `Animal` and defines its own `__init__`, which only sets the colour. "Because every `Cat` is also an `Animal`, creating a `Cat` still runs `Animal`'s `__init__` automatically, so `age` is always set." (Expected answer: False)

⸻

**Why?**

☑ Ambiguous
☐ Oversimplified
☐ Technically questionable
☐ Too easy
☐ Other: __________

**Brief explanation:**

The statement mixes a true reason ("every `Cat` is also an `Animal`") with a false conclusion (`Animal`'s `__init__` runs automatically), so it is unclear which part I am supposed to judge. It would be clearer to ask only about the conclusion: "Creating a `Cat` runs `Animal`'s `__init__` automatically."

⸻

---

## ④ One-Minute Reflection

**One thing I am still unsure about:**

When to use `super()`. I understand that a subclass's `__init__` overrides the parent's, so the parent's has to be called explicitly, but I am not sure when to use `super().__init__(age)` and when to name the parent with `Animal.__init__(self, age)`.

⸻
