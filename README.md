# Random Note Generator

A small music practice tool that generates a random musical note on demand.

I built this while learning Python as a way to apply programming concepts (loops, input handling, and randomness) to a real teaching need. I was not satisfied with most random note generators available online because they typically only use the 12 pitch classes and ignore enharmonic spellings. For students learning to read music, that creates a gap between practice and real notation.

I primarily use this with my guitar students to help them memorize the notes across the fretboard. Guitarists often learn patterns and shapes first, which can delay true note recognition. The goal of this tool is to force active recall: a student sees a note and must immediately locate it on the instrument.

---

## Why enharmonics matter

Western music has 12 pitches per octave, but notation uses 7 letter names (A–G). Because each letter must appear once in a scale, some pitches require alternate spellings:

* E# sounds the same as F
* Cb sounds the same as B
* A# and Bb are the same pitch

These are called **enharmonic equivalents**.

In real sheet music and jazz charts, these spellings appear regularly. A student who only practices with simplified note systems often struggles when encountering them in actual repertoire. This generator intentionally includes enharmonics so students practice reading notation as it truly appears.

---

## Features

* Press Enter to generate a random note
* Type `exit` to quit
* Includes naturals, sharps, flats, and enharmonics (Cb, Fb, E#, B#)

---

## Run locally

Requires Python 3:

```bash
python3 main.py
```

---

## Example

Welcome to the random note generator!
Press Enter to generate a random note, or type 'exit' to quit:
Your random note is: Gb

---

## Classroom Use

A browser version is also available so students can use the tool instantly without installing Python.
Link: https://chriltz.github.io/Random-Note-Generator-/
