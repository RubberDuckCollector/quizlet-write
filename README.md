---
lang: en-GB
---

# Table of contents

<!-- vim-markdown-toc GFM -->

* [Quizlet write my version](#quizlet-write-my-version)
* [Install](#install)
* [Uninstall](#uninstall)
* [Running](#running)
* [Disclaimers, Prerequisites, and Terminology](#disclaimers-prerequisites-and-terminology)
    * [How to type a standalone accent character](#how-to-type-a-standalone-accent-character)
* [Hints](#hints)
    * [Hints settings](#hints-settings)
* [Features](#features)
    * [Input for the program:](#input-for-the-program)
* [Notes](#notes)

<!-- vim-markdown-toc -->

# Quizlet write my version

- Find the flashcards that work with this program here: https://github.com/RubberDuckCollector/my-flash-cards

[Click here for the build log](https://github.com/RubberDuckCollector/quizlet-write/blob/main/BUILD_LOG.md)

# Install

Run this command from where you want this project to be: `git clone https://github.com/RubberDuckCollector/quizlet-write.git`

# Uninstall

To uninstall, simply delete the folder you copied this project to. All of its data will be inside of that.

# Running

Run `python3 -m venv venv`.
Run `source venv/bin/activate`.
Run `python main.py` to learn what the program expects of you to start a session.


# Disclaimers, Prerequisites, and Terminology

- **NOT TESTED/ADAPTED FOR WINDOWS, ONLY MACOS AND LINUX**
- Due to how [datetime](https://docs.python.org/3/library/datetime.html) formats the time, filenames may have colons in them.
- A "session" is one completion of all the flashcards from a file. A completed session means you've answered all the cards correctly, once.
- If you wait until tomorrow to finish a session, you'll get credit for the day you finish the session on. e.g. starting a session on the 1st of January but finishing it on the 2nd of January will increase the counter for the 2nd of January.

- a Python version >= 3.10
- [matplotlib](https://matplotlib.org/)

## How to type a standalone accent character

- ***To type an "umlaut" by itself (¨) on a UK layout keyboard***
    - Mac: opt + u, then press Space
    - Linux: hold AltGr and press `[` twice
    - Windows: With numlock on, hold down Alt and then press 0168, then release Alt.
- ***To type an acute accent by itself (´) on a UK layout keyboard***
    - Mac: opt + e, then press Space
    - Linux: hold AltGr and press `;` twice
    - Windows: With numlock on, hold down Alt and then press 0180, then release Alt.

# Hints

The user types the answer to the flashcard prompt.
There is a hint system for this app. For example, `easy` gives the user the first 3 characters of each space-separated word on the flashcard, and `very-hard` removes the hint entirely.

## Hints settings

There are different hint settings. See help screen/potential error messages to see all hints. The current hints as of 2025-11-27 are:

| Hint name          | function                                                                                                                                                                         |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `easy`             | gives the user the first 3 characters of each space-separated word on the flashcard                                                                                              |
| `normal`           | gives the first character of the flashcard answer                                                                                                                                |
| `hard`             | only gives content inside brackets `()` and symbols                                                                                                                              |
| `hard-with-spaces` | same as `hard` but spaces `" "` are present instead of underscores `_`                                                                                                           |
| `random-char`      | gives the first x characters of the answer, but each subsequent character also has a 40% chance of being shown. The exact figures depend on how they're implemented in the code. |
| `very-hard`        | no hints!                                                                                                                                                                        |

# Features

- Overall the same as Quizlet Write (type the answer on the flashcard)
- Can have multiple sessions going at the same time (they're all tracked independently).
- Can generate consistency graphs of correct answers vs number of cards answered.

## Input for the program:

- a text file in the format `content|more-content`, on each line of the file like this:

```txt
hello (spanish)|hola
goodbye (spanish)|adiós
how are you? (spanish)|¿qué tal?
hello (japanese)|こんにちは
```

It must be this way for the whole length of the file, save for empty lines and lines starting with a `#`. They'll be ignored by the program as code comments/handled separately.

# Notes

none
