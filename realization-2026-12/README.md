# Ciaccona, BWV 1004a: December 2026 realization

The current version of this project's orchestral Chaconne, by Claude (Anthropic) with the
repository owner. It is a new orchestration, separate from the earlier Codex realization in
`ly/` and `score/`, which is unchanged.

| | |
| --- | --- |
| Conductor score, 15 pages, 11×17 | [out/bwv1004a.pdf](out/bwv1004a.pdf) |
| Mock-up with recorded orchestral samples, about 14 minutes | [out/BWV1004a_mockup.mp3](out/BWV1004a_mockup.mp3?raw=1) |
| MIDI | [out/bwv1004a.midi](out/bwv1004a.midi?raw=1) |
| **The music, in editable text** | [tools/music.py](tools/music.py) |

## Approach

The accompaniment is written out by hand, variation by variation: 54 sections, about 1,280
part-bars. Each section has one idea of its own.

The model is Bach's own practice when he turned solo violin music into orchestral music
(the E major Preludio, BWV 1006, became the Sinfonia of Cantata 29). The violin line
stays whole. The orchestra punctuates it, answers it, or sings against it.

The forces are those of the earlier realization, Leipzig around 1730: 2 flutes, 2 oboes, bassoons, 2 horns and 2 trumpets in D, timpani
(D, A), strings, violone.

## Plan

| Bars | Idea |
| --- | --- |
| 1–8 | Theme: strings, oboes, bassoons |
| 9–24 | Solo oboe has the dotted line, then second violins and violas. The chromatic descent is in the second violins (17), then the bass (21) |
| 25–48 | Cello answers the violin. Oboes recall the theme's rhythm. Lament bass with sighing oboes (33). Oboe solo (41). Short-short-long figure thrown between winds and bass (45) |
| 49–56 | Cellos take the line, flutes enter with falling sighs. Then oboes sound the ground, D C B♭ A |
| 57–76 | Two-part writing, flute echoes, dotted chords, first summit with full woodwind |
| 77–88 | Sudden *pp*: pulsing low strings under held flutes, growing to the high violin runs |
| 89–120 | Arpeggios. Bach's top notes become an oboe cantilena, then a violin and oboe duet, then full woodwind |
| 121–128 | Accompanied recitative, then the theme returns, *ff*: the summit of Part I |
| 129–132 | Letting go. Flutes, then oboes, bassoons and violone fall silent with each broken phrase, until only strings are left |
| 133–148 | After a breath, D major: muted strings. Only the melody moves; the inner parts hold. One flute joins at 142 |
| 149–176 | The three repeated notes spread from violins to horns, trumpet II and drums, then everyone |
| 177–184 | A chorale for woodwind and horns alone |
| 185–208 | Strings return under a solo flute. One long crescendo to the crown, with trumpets held back until 197 |
| 209–228 | D minor, strings only. Oboe at 213. The flutes' sighs from bar 49 return at 221 |
| 229–240 | The long A, held by distant horns while an oboe sings the moving voice. Then a chromatic climb |
| 241–257 | Triplets. The orchestra stops in 248. Theme with brass and drums (249), then a fade to a bare D |

## The long line

Each part has one goal: the theme's return at bar 126, the D-major crown at 201, and the last
theme at 249, which is *f* and then fades. The tempo relaxes only at the main joints.

The hinge of the piece is the turn to D major at 133 (6:50 in the mock-up). The orchestra
thins out phrase by phrase from 129, there is a breath, and then only the melody moves.

## Choices open to argument

- **Quiet ending.** The last five bars fade to *pp*. For a loud ending, change the marks from bar 253 in `DYN` and extend the wind and brass parts.
- **Brass in D minor.** Horns hold A at 229–236. Horns, trumpets and drums play in the theme at 249. The Codex score keeps them out of the minor.
- **Wind chorale at 177.** The strings are silent for eight bars where most readings stay at full strength.
- **Bars 89–120 and 201–208.** The arpeggios are written out in 32nds after Bach's pattern in bar 89.

## Checked by program (`tools/check.py`)

- All 3,123 of Bach's notes are present. 3,112 are struck at their onset; 11 repeated notes in bars 133–148 are held instead.
- Every part is in range. Horns, trumpets and timpani have only natural notes.
- Added notes a semitone from another part are listed by bar. On review, those left are passing notes, suspensions, pedals, or dissonances in Bach's own text.
- Parallel fifths and octaves between independent lines are listed by bar. Those judged faults were corrected. Those left are doublings, meetings with fast figuration, or Bach's own.
- LilyPond engraves without warnings.
- The mock-up's pitch content was compared with the score bar by bar and follows it closely (median correlation 0.87).

## Not checked

- **Balance.** Claude cannot hear. The mock-up was balanced from measured levels, and shaped by the repository owner's response to an earlier draft.
- The parts have not been tried by players. The score has slurs but no other bowings, no wind breath marks, no continuo figures, and no separate parts.
- Flute I goes to e''' (bar 236) and the oboes to d''', which is high for period instruments.

## Rebuilding

```
pip install lilypond
python3 build.py
python3 build.py audio /path/to/VSCO-2-CE      # needs numpy, scipy, soundfile, ffmpeg
```

Change notes or dynamics in `tools/music.py`; `parts.ily` is generated from it.

## Credits

Music: Johann Sebastian Bach. Violin source: Hajo Dezelski / Mutopia Project, after the
Bach-Gesellschaft edition. Samples: VSCO 2 Community Edition, Versilian Studios (CC0).
Realization: Claude (Anthropic), with the repository owner. CC BY-SA 3.0, as for the rest
of the repository.
