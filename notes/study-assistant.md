# What if the answer isn’t in the notes?

Search for `semaphore` in the CampusOS [compiler design notes](https://github.com/Waseem2211-ul/CampusOS/blob/6e0f8a70644f6cad3b8393a6b62bd639a20edf18/sample-notes.txt) and the local study assistant finds nothing. Ask *“What is a semaphore?”* and it returns a sentence about lexical analysis, complete with a page number.

The difference is the word **is**. The [local search function](https://github.com/Waseem2211-ul/CampusOS/blob/6e0f8a70644f6cad3b8393a6b62bd639a20edf18/server/study.py) removes some common words, then looks for substrings. The last two letters of *analysis* match *is*. The citation points to a real sentence, but that sentence doesn’t answer the question.

## How the two projects fit together

[CareerVerse AI](https://github.com/Waseem2211-ul/CareerVerse-AI) recommends a project and a way to check it. In its [sample profile](https://github.com/Waseem2211-ul/CareerVerse-AI/blob/8601c5060d40174cefbe81ebfadc8612a43bd6e2/frontend/test/planner.test.js), a beginner picks AI & ML, a creative work style, and four skills — Python, JavaScript, React and APIs.

The AI Application Developer role scores **92/100**. The interest contributes 50 points, four out of five skills contribute 32, and work style adds 10. The missing skill is LLM evaluation. The [project brief](https://github.com/Waseem2211-ul/CareerVerse-AI/blob/8601c5060d40174cefbe81ebfadc8612a43bd6e2/frontend/src/data/paths.js) asks for a study assistant and a ten-question test.

[CampusOS](https://github.com/Waseem2211-ul/CampusOS) already has a study assistant. This experiment isolates its local search so we can check the evidence before a model writes an answer.

## Results on one page of notes

The check uses eight questions with a known supporting phrase and two questions whose answers are absent. A match needs the expected phrase and the correct page citation. For the last two questions, the desired result is an empty source list.

| Check | Result |
| --- | ---: |
| Supporting sentence ranked first | 7 of 8 |
| Supporting sentence in the first three | 8 of 8 |
| No source returned for an unanswered question | 0 of 2 |

For *“What does a token identify?”* the definition came second, after a sentence about lexical analysis. For *“Who invented the compiler?”* the heading *Compiler design* ranked first. Matching a topic and finding evidence for a specific fact are different tasks.

These results describe one small, hand-written example. They don’t measure model accuracy or performance on other documents.

## Reproduce the check

Use Python 3.11 or newer and Git. From a fresh directory on Linux or macOS, run the following commands. The second checkout pins the version of CampusOS used here.

```sh
git clone https://github.com/Waseem2211-ul/Waseem2211-ul.git
git clone https://github.com/Waseem2211-ul/CampusOS.git
git -C CampusOS checkout --detach 6e0f8a70644f6cad3b8393a6b62bd639a20edf18
python3 -m venv .venv
.venv/bin/python -m pip install -r CampusOS/requirements.txt
.venv/bin/python Waseem2211-ul/notes/check_retrieval.py CampusOS
```

The [script](check_retrieval.py) prints every question and its result. It calls the local function with `cloud=False` and needs no account, API key or running server.

## What I’d test next

I’d compare whole-word matching with the current substring search using the same ten questions. That should remove the accidental match inside *analysis*. The inventor question is harder because *compiler* really does appear in the notes. I’d add more questions that share a topic with the text but ask for a missing fact, then check how often the assistant correctly returns no source.

[Back to my profile](https://github.com/Waseem2211-ul)
