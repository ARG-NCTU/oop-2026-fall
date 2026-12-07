# AI Tutor for AOOP 2026

## Part A: True or False

### AI Tutor Learning Record

Topic: OpenClaw, Ollama, and Local AI Models  
Date: 2026/12/07

### ① Check My Understanding

Questions completed: 5 / 5

Correct answers: 3 / 5

Answers revised after AI hints: 0 / 5

### ② My Misconception

**Before:**

I thought that shutting down WSL might delete Ubuntu or the AI models I had downloaded. I also thought that if the Gateway port was listening, the OpenClaw chat should work normally.

---

**Now:**

I understand that `wsl --shutdown` only stops the running WSL environment and does not delete the installed files. I also learned that a listening port does not guarantee that the AI can successfully respond to messages. The Gateway and the model still need to work together correctly.

---

### ③ Challenge the AI

**One AI-generated question I challenged:**

"When `ss -ltn` shows a service listening on port 18789, it confirms that the port has a listener, but it does not by itself prove that the OpenClaw web chat can successfully answer messages."

---

**Why?**

☐ Ambiguous  
☑ Oversimplified  
☐ Technically questionable  
☐ Too easy  
☐ Other: __________

**Brief explanation:**

At first, I thought that seeing `LISTEN` meant OpenClaw was working. However, I later realized that it only shows that a service is listening on the port. The chat might still have other problems, such as the Gateway not processing requests correctly or the AI model not responding.

---

### ④ One-Minute Reflection

**One thing I am still unsure about:**

I am still not very familiar with how OpenClaw manages its Gateway and AI requests. I can follow the installation steps, but I still need more practice understanding the error messages and solving connection problems by myself.

---

## Part B: LeetCode-style Lecture Code Transfer

### AI Tutor Learning Record — Practical Challenge

Name: 114511074  
Date: 2026/12/07  
Topic: OpenClaw, Ollama, and Local AI Models

### 1. Today’s Challenge

**Core concept from today's lab:**

Learning how to set up OpenClaw in Ubuntu and connect it to a local AI model using Ollama.

---

**Practical challenge title:**

Running a Local AI Assistant with OpenClaw

---

### 2. My Initial Approach — Before AI Help

**My approach:**

At first, I planned to follow the GitHub instructions and install everything step by step. I thought I could start using OpenClaw after downloading the AI model, but I was not familiar with how the Gateway and other settings worked.

---

### 3. AI Tutor Help

**Did you ask the AI Tutor for help?**

☐ No — I solved it independently  
☑ Yes — I received one or more hints

**The most useful help from AI was:**

"Try running the AI model directly through Ollama first to check whether the problem is with the model or OpenClaw."

---

**It helped me realize that:**

I should check each part separately instead of reinstalling everything whenever something goes wrong. I learned to use commands such as `ollama list`, `ollama ps`, `free -h`, and `ss -ltn` to understand what was happening.

---

### 4. My Revision

**Did you change your approach after interacting with AI?**

☐ No  
☑ Yes

**What did you change, and why?**

At first, I tried restarting OpenClaw when the chat was not responding. Later, I followed the troubleshooting steps and checked the Gateway, Ollama, and system memory separately. This helped me understand that a connection problem does not always mean the AI model is broken.

---

### 5. Verification

**My final setup:**

☑ Ollama installed successfully  
☑ Qwen3.5 9B downloaded successfully  
☑ OpenClaw installed successfully  
☑ Gateway started and port checked  
☑ Local AI model responded successfully  
☐ OpenClaw web chat fully verified

**One test I performed:**

Input: Ask Qwen3.5 9B in Ubuntu, "What is 1 + 1?"

Expected output: 2

Actual output: 2

**Remaining problem:**

The AI model worked correctly through Ollama, but the OpenClaw web chat did not consistently return a response. I also experienced Gateway connection problems and needed to restart WSL during the troubleshooting process.

---

### 6. One-Minute Reflection

**What idea from the lab did you transfer to this new problem?**

I learned how to set up a local AI model and connect different tools together. I also practiced using Ubuntu commands to check whether the services were running and identify possible problems.

---

**One thing I understand better now:**

I understand the relationship between Ollama, the AI model, and OpenClaw better than before. This lab was more difficult than I expected because I encountered several installation and connection problems. Although the web chat issue has not been completely solved, I learned that checking each part separately is an important part of debugging.
