\version "2.24.0"
% Ciaccona from Partita II, BWV 1004 -- orchestral realization (BWV 1004a project)
% Layout only. The notes are written in tools/music.py and rendered to parts.ily.

\include "parts.ily"

#(set-default-paper-size "11x17")
#(set-global-staff-size 14)

\header {
  title = "Ciaccona"
  subtitle = "from Partita II in D minor for solo violin, BWV 1004"
  subsubtitle = "in an imagined orchestral version, BWV 1004a"
  composer = "Johann Sebastian Bach (1685–1750)"
  arranger = "Orchestral realization: Claude (Anthropic), December 2026"
  copyright = "CC BY-SA 3.0 · violin source: Mutopia Project (H. Dezelski) after the Bach-Gesellschaft edition"
  tagline = ##f
}

\paper {
  top-margin = 12\mm  bottom-margin = 12\mm  left-margin = 14\mm  right-margin = 12\mm
  indent = 30\mm  short-indent = 14\mm
  ragged-last-bottom = ##t
  system-system-spacing.basic-distance = #16
  system-system-spacing.padding = #5
}

keysStd = { \time 3/4 \key d \minor s2.*132 \key d \major s2.*76 \key d \minor s2.*49 \bar "|." }
keysNone = { \time 3/4 s2.*257 \bar "|." }

pair = #(define-music-function (a b) (ly:music? ly:music?) #{ \partCombine #a #b #})

scoreMusic = <<
  \new StaffGroup = "legni" <<
    \new Staff \with { instrumentName = "Flauto traverso I" shortInstrumentName = "Fl. I" midiInstrument = "flute" } << \marks \keysStd \fluteOne >>
    \new Staff \with { instrumentName = "Flauto traverso II" shortInstrumentName = "Fl. II" midiInstrument = "flute" } << \keysStd \fluteTwo >>
    \new Staff \with { instrumentName = "Oboe I" shortInstrumentName = "Ob. I" midiInstrument = "oboe" } << \keysStd \oboeOne >>
    \new Staff \with { instrumentName = "Oboe II" shortInstrumentName = "Ob. II" midiInstrument = "oboe" } << \keysStd \oboeTwo >>
    \new Staff \with { instrumentName = "Fagotti" shortInstrumentName = "Fg." midiInstrument = "bassoon" } << \keysStd { \clef bass \bassoon } >>
  >>
  \new StaffGroup = "ottoni" <<
    \new Staff \with { instrumentName = \markup \center-column { "2 Corni" "in D" } shortInstrumentName = "Cor." midiInstrument = "french horn" \omit KeySignature }
      << \keysNone { \transposition d \transpose d c' \pair \hornOne \hornTwo } >>
    \new Staff \with { instrumentName = \markup \center-column { "2 Trombe" "in D" } shortInstrumentName = "Tr." midiInstrument = "trumpet" \omit KeySignature }
      << \keysNone { \transposition d' \transpose d' c' \pair \trumpetOne \trumpetTwo } >>
  >>
  \new Staff \with { instrumentName = \markup \center-column { "Timpani" "in D, A" } shortInstrumentName = "Timp." midiInstrument = "timpani" \omit KeySignature } << \keysNone { \clef bass \timpani } >>
  \new StaffGroup = "archi" <<
    \new Staff \with { instrumentName = "Violino I" shortInstrumentName = "Vl. I" midiInstrument = "string ensemble 1" } << \keysStd \violinOne >>
    \new Staff \with { instrumentName = "Violino II" shortInstrumentName = "Vl. II" midiInstrument = "string ensemble 1" } << \keysStd \violinTwo >>
    \new Staff \with { instrumentName = "Viola" shortInstrumentName = "Va." midiInstrument = "string ensemble 1" } << \keysStd { \clef alto \viola } >>
    \new Staff \with { instrumentName = "Violoncello" shortInstrumentName = "Vc." midiInstrument = "cello" } << \keysStd { \clef bass \cello } >>
    \new Staff \with { instrumentName = \markup \center-column { "Violone" "e Continuo" } shortInstrumentName = "Cont." midiInstrument = "contrabass" } << \keysStd { \clef bass \transposition c \continuo } >>
  >>
>>

\score {
  \scoreMusic
  \layout {
    \context { \Score
      rehearsalMarkFormatter = #format-mark-box-alphabet
      \override BarNumber.break-visibility = ##(#f #f #t)
      \override MetronomeMark.font-size = #1
      \override DynamicText.font-size = #0.5
      skipBars = ##f
    }
    \context { \Staff soloText = #"I" soloIIText = #"II" aDueText = #"a 2" }
    \context { \Voice \override TupletBracket.bracket-visibility = ##f \override TupletNumber.stencil = ##f }
    \context { \Staff \RemoveEmptyStaves \override VerticalAxisGroup.remove-first = ##f }
  }
}
\score {
  \scoreMusic
  \midi { }
}
