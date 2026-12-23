"""The orchestration itself, written out by hand, one entry per variation.

Notation: LilyPond pitches (absolute) and durations; '|' separates bars; a duration carries over.
  B('v1')          Bach's own engraved voice(s) of the violin source: v1..v4, 'all'
  B('r1')          Bach's voices ranked from the top in each bar
  B('arp')         his chords written out in the 32nd-note pattern he gives in bar 89
  '=vc'            the same notes as another part
  R                a bar's rest;  .  staccato,  -  tenuto,  >  accent,  ( )  slur,  ~  tie
"""
class B:
    def __init__(s, spec, shift=0): s.spec, s.shift = spec, shift

SECTIONS = []
def sec(a, b, idea, **parts): SECTIONS.append((a, b, idea, parts))

# ======================================================================= I. D MINOR
sec(1, 8, 'Theme. Strings, oboes, bassoons: the sarabande, plainly.',
 v1="r4 a'4. a'8 | e''4 e''4. e''8 | f''4 d''4. c''8 | bes'4 a' g'16( f' e' f') | g'16( e' f' d') a'4. a'8 | e''4 e''4. e''8 | f''4 d''4. d''8 | bes''4 a''8. g''32( f'') g''8. e''16",
 v2="r4 f'4. f'8 | bes'4( a'2) | f'4 f'4. f'8 | g'4 f' e' | d'4 f'4. f'8 | bes'4( a'2) | f'4 f'4. f'8 | d''4 cis''4. cis''8",
 va="r4 d'4. d'8 | g'4 g'2 | a'4 d'4. d'8 | d'4 d' a | a4 d'4. d'8 | g'4 g'2 | a'4 d'4. d'8 | e'4 e'2",
 vc="r4 d2 | d4( cis2) | d4( bes,2) | g,4 a, cis | d4 d2 | d4( cis2) | d4( bes,2) | g,4 a,2",
 cb='=vc', bn='=vc', ob1='=v1', ob2='=v2')

sec(9, 12, 'Concertino: solo oboe has the dotted inner voice over bassoon; strings touch the chords.',
 ob1="d'8. e'16 f'8. g'32( a') bes'8. a'16 | g'8. f'16 g'8. bes'16 a'8. g'16 | f'8. e'16 f'8. a'16 g'8. f'16 | e'8. d'16 e'8. g'16 f'8. e'16",
 bn="d2. | d4( cis2) | d4 bes,4 r8. g,16 | a,2 r8. a,16",
 v1="f''8. r8 r2 | e''8. r8 e''8. r8 r4 | f''8. r8 d''8. f''16 e''8. d''16 | d''8. r8 cis''8. r8 r8. a''16",
 v2="d''8. r8 r2 | bes'8. r8 a'8. r8 r4 | a'8. r8 f'8. r8 r4 | a'8. r8 e'8. r8 r8. cis''16",
 va="a8. r8 r2 | g8. r8 g8. r8 r4 | a8. r8 d'8. r8 r4 | a8. r8 a8. r8 r8. e'16",
 vc="d8. r8 r2 | d8. r8 cis8. r8 r4 | d8. r8 bes,8. r8 r8. g,16 | a,8. r8 a,8. r8 r8. a,16")

sec(13, 16, 'The same line passes to second violins and violas; the first violins answer above.',
 v1="f''8. r8 r2 | e''8. r8 e''8. r8 r4 | e''8. r8 d''8. f''16 e''8. cis''16 | d''8. e''16 d''4 cis''8. d''16",
 v2="d'8. e'16 f'8. g'32( a') bes'8. a'16 | g'8. f'16 g'8. bes'16 a'8. g'16 | f'8. e'16 f'8. a'16 g'8. e'16 | f'8. g'16 e'2",
 va="d'8. e'16 f'8. g'32( a') bes'8. a'16 | g'8. f'16 g'8. bes'16 a'8. g'16 | f'8. e'16 f'8. a'16 g'8. e'16 | a4 a2",
 ob1="d''8. r8 r2 | bes'8. r8 a'8. r8 r4 | a'8. r8 r2 | R",
 vc="d8. r8 r4 d8. d16 | d8. r8 cis8. r8 r8. cis16 | d8. r8 bes,8. r8 r8. bes,16 | a,8. g,16 a,2",
 cb='=vc')

sec(17, 20, 'The falling chromatic line stays in the second violins, so the bass moves by fifths beneath it.',
 v1=B('v1'), v2="d'8 r r4 r8. d''16 | cis''4( c''4) r8. c''16 | b'4( bes'4) r8. bes'16 | a'8. b'16 cis''8. d''16 e''8. cis''16",
 va="f'4 f'4. f'8 | g'4( fis'2) | f'4( d'2) | d'4 e'2",
 vc="d4 d4. d8 | a,4 d4. d8 | g,4 g4. g,8 | a,4 a,4. a,8", bn='=vc')

sec(21, 24, 'Now the bass itself takes the chromatic descent; oboes in thirds.',
 v1=B('v1'), ob1=B('v1'),
 v2="d''8. bes'32( c'') d''8. e''32( f'') g''8. d''16 | cis''8. g''16 fis''8. e''16 fis''8. c''16 | b'8. d''16 bes'8. bes'32( a') bes'8. gis'16 | a'8. e''16 a'4 e'8. a16",
 ob2='=v2',
 va="f'4 f' d' | a'4 a'4. a'8 | g'4 g'8. d'16 d'4 | d'4 e' a",
 vc="d4 d4. d8 | cis4( c4.) c8 | b,4( bes,4.) gis,8 | a,4 a,4. a,8", cb='=vc', bn='=vc')

sec(25, 28, 'Eighth notes begin: cello answers the violin, inner strings mark beats two and three.',
 v1=B('all'),
 v2="r4 a'8. r8 a'8. r8 | r4 e'8. r8 e'8. r8 | r4 f'8. r8 d'8. r8 | r4 cis'8. r8 cis'8. r8",
 va="r4 f'8. r8 f'8. r8 | r4 a8. r8 a8. r8 | r4 d'8. r8 bes8. r8 | r4 a8. r8 a8. r8",
 vc="d4 r8 d( a, d) | d4 cis8( a, cis e) | f4 bes,4 g,4 | g,4 a,8( g, f, e,)", cb='=vc')

sec(29, 32, 'Sixteenths: oboes recall the rhythm of the theme above them.',
 v1=B('all'),
 ob1="r4 f''4. f''8 | d''4 e''4. e''8 | f''4 d''4 r | d''4( cis''4.) r8",
 ob2="r4 a'4. a'8 | bes'4 g'4. g'8 | a'4 g'4 r | b'4( a'4.) r8",
 v2="a'8. r8 d'8. r8 a'8. r8 | d'8. r8 a'8. r8 e'8. r8 | f'8. r8 d'8. r8 ees'8. r8 | f'8. r8 e'8. r8 e'8. r8",
 va="f'8. r8 f'8. r8 f'8. r8 | bes8. r8 e'8. r8 cis'8. r8 | a8. r8 bes8. r8 bes8. r8 | d'8. r8 cis'8. r8 a8. r8",
 vc="d,8 d a, d f a, | g,8 d cis e a, cis | d8 f bes, d g, bes, | gis,8 d a, cis a,4", cb="d4 d d | g,4 cis a, | d4 bes, g, | gis,4 a, a,")

sec(33, 36, 'Concertino again: lament bass in cello and bassoon, oboes in a chain of falling sighs.',
 v1=B('all'),
 ob1="r4 f''4( e'') | r4 e''4( d'') | r4 d''4( c'') | r4 cis''2",
 ob2="r4 d''4( b') | r4 c''4( a') | r4 bes'4( g') | r4 g'4( e')",
 va="a4 r r | e'4 r r | g4 r r | d'4 r r",
 vc="d4 d4. d8 | cis4( c4.) c8 | b,4( bes,4.) bes,8 | a,4 a,4. a,8", bn='=vc')

sec(37, 40, 'The lament again, broken into walking eighths; ripieno strings return in repeated quarters.',
 v1=B('all'),
 v2="a'4- a'- b'- | a'4- a'- fis'- | g'4- g'- e'- | f'4- e'- a'-",
 va="f'4- f'- e'- | e'4- d'- d'- | d'4- d'- cis'- | d'4- c'- e'-",
 vc="d8 a, d f d b, | cis8 e c a, d c | b,8 d bes, g, a, a | a,8 d a, e a, cis", cb="d4 d d | cis4 c c | b,4 bes, a, | a,4 a, a,")

sec(41, 44, 'Second violins have the figuration low down; a solo oboe sings over them.',
 v2=B('all'),
 ob1="r4 f''2~ | f''8( e'') fis''4.( a''8) | g''4.( d''8) bes''4 | g''4( f''4 e'')",
 va="a4 a2 | a4 d'2 | d'4 d' bes | a4 a a",
 vc="d4 d,4 r8 d | cis4( c2) | bes,4 bes, g, | a,4 f, a,", bn='=vc')

sec(45, 48, 'Both violins together; winds and bass throw a short-short-long figure back and forth.',
 v1=B('all'), v2=B('all'),
 ob1="d''4 r8 a'16. a'. a'8. d''. | e''4 r8 d''16. d''. d''8. d''. | d''4 r8 bes'16. bes'. bes'8. d''. | f''4 e'' e''",
 ob2="f'4 r8 f'16. f'. f'8. f'. | g'4 r8 fis'16. fis'. fis'8. fis'. | g'4 r8 g'16. g'. g'8. g'. | a'4 a' g'",
 va="a4 r8 d'16. d'. d'8. d'. | a4 r8 a16. a. a8. a. | d'4 r8 d'16. d'. d'8. d'. | d'4 cis' cis'",
 vc="d8 d16. d. d8 r a,4 | cis8 cis16. cis. c8 r c4 | bes,8 bes,16. bes,. bes,8 r g,4 | a,8 a,16. a,. a,8 r a,4", cb='=vc', bn='=vc')

sec(49, 52, 'The cellos take the line an octave down. Flutes enter for the first time, in falling sighs.',
 vc=B('all', -12),
 fl1="f''4.( e''8 d''4) | e''4.( d''8 c''4) | d''4.( c''8 bes'4) | a'2( cis''4)",
 fl2="d''2( bes'4) | c''2( a'4) | bes'2( g'4) | e'2( a'4)",
 v2="f'2( g'4) | e'2( f'4) | d'2( e'4) | e'2.",
 va="a2( bes4) | g2( a4) | f2( g4) | a2( cis'4)",
 cb="d2 bes,4 | c2 a,4 | bes,2 g,4 | a,2.")

sec(53, 56, 'Rising arpeggios over a running bass; oboes sound the ground, D C B-flat A, in long notes.',
 v1=B('all'),
 ob1="d''2 d''4 | c''2 c''4 | bes'2 bes'4 | a'2.", ob2='=ob1',
 v2="r8 a'8. r a'. r g'. | r8 g'8. r g'. r f'. | r8 f'8. r f'. r e'. | r8 e'8. r e'. r e'.",
 va="r8 f'8. r f'. r d'. | r8 e'8. r e'. r c'. | r8 d'8. r d'. r bes. | r8 a8. r cis'. r cis'.",
 vc="d8 f d a, bes, g, | c8 e c g, a, f, | bes,8 d bes, f, g, e, | a,8 e a, e, a, g,", cb="d2 bes,4 | c2 a,4 | bes,2 g,4 | a,2.")

sec(57, 60, 'Two-part writing shared by oboe (upper part) and second violins (lower), over dry bass notes.',
 ob1=B('v1'), v2=B('v4'),
 ob2="R | R | R | r4 e'8 r r4",
 va="f'4 r8 a8. bes4 | e'4 r8 g8. a4 | d'4 r8 f8. bes4 | a8( d') d'16( cis' d' b) cis'8 r",
 vc="d4 r8 d g,4 | c4 r8 c f,4 | bes,4 r8 bes, g,4 | a,4 a,2", bn='=vc')

sec(61, 64, 'The same with first violins; the flutes catch the little turn and echo it.',
 v1=B('v1'), ob1="f''8 r8 d''8 r r4 | e''8 r c''8 r r4 | d''8 r bes'8 r r4 | R", v2=B('v4'),
 fl1="r2 g''16( fis'' g'') d'' | r2 f''16( e'' f'') c'' | r2 e''16( d'' e'') b' | R",
 fl2="r2 bes'16( a' bes') g' | r2 a'16( g' a') f' | r2 g'16( fis' g') e' | R",
 va="f'4 r d' | e'4 r c' | d'4 r e' | cis'4 a cis'",
 vc="d4 r bes, | c4 r a, | bes,4 r g, | a,4 a, a,", cb='=vc', bn='=vc')

sec(65, 68, 'Scales begin; the accompaniment tightens to overture-like dotted chords.',
 v1=B('v1'),
 v2="a'4 r8. a'16 g'4 | g'4 r8. g'16 f'4 | f'4 r8. f'16 g'4 | e'4 r8. e'16 e'4",
 va="f'4 r8. f'16 d'4 | e'4 r8. e'16 c'4 | d'4 r8. d'16 bes4 | a4 r8. a16 a4",
 vc="d4 r8. d16 bes,4 | c4 r8. c16 a,4 | bes,4 r8. bes,16 g,4 | a,4 r8. a,16 a,4", cb='=vc')

sec(69, 72, 'The scales turn upward, both violins; oboes and bassoons add their weight.',
 v1=B('all'), v2=B('all'),
 ob1="d''4 r8. d''16 d''4 | c''4 r8. c''16 c''4 | bes'4 r8. bes'16 bes'4 | a'4 r8. a'16 cis''4",
 ob2="a'4 r8. a'16 g'4 | g'4 r8. g'16 f'4 | f'4 r8. f'16 g'4 | e'4 r8. e'16 g'4",
 va="f'4 r8. f'16 d'4 | e'4 r8. e'16 c'4 | d'4 r8. d'16 d'4 | cis'4 r8. cis'16 e'4",
 vc="d4 r8. d16 bes,4 | c4 r8. c16 a,4 | bes,4 r8. bes,16 g,4 | a,4 r8. a,16 a,4", cb='=vc', bn='=vc')

sec(73, 76, 'First summit: full woodwind in the rhythm of the theme, bass striding in eighths.',
 v1=B('all'), v2=B('all'),
 fl1="a''4 a''4. a''8 | a''4 a''4. a''8 | bes''4 bes''4. bes''8 | a''4 a''4. a''8",
 fl2="f''4 f''4. f''8 | fis''4 fis''4. fis''8 | g''4 g''4. g''8 | e''4 g''4. g''8",
 ob1="d''4 d''4. d''8 | d''4 d''4. d''8 | d''4 d''4. d''8 | cis''4 e''4. e''8",
 ob2="a'4 a'4. a'8 | a'4 a'4. a'8 | bes'4 bes'4. bes'8 | a'4 a'4. a'8",
 va="f'4 f'4. f'8 | fis'4 fis'4. fis'8 | g'4 g'4. g'8 | e'4 e'4. e'8",
 vc="d8 d, f, a, d4 | c8 a, fis, a, c4 | bes,8 g, bes, d g4 | a,8 e cis e a,4", cb="d4 d d | c4 c c | bes,4 bes, g, | a,4 a, a,", bn='=cb')

sec(77, 80, 'Sudden hush. Low strings pulse on the lament; two flutes hold long notes above.',
 v1=B('all'),
 fl1="a''2( b''4) | a''2. | g''2. | f''2( e''4)",
 fl2="f''2( e''4) | e''2( ees''4) | d''2( cis''4) | d''2( cis''4)",
 v2="f'8-( f'- f'- f'-) e'-( e'-) | e'8-( e'- e'- e'-) ees'-( ees'-) | d'8-( d'- d'- d'-) cis'-( cis'-) | d'8-( d'- d'- d'-) cis'-( cis'-)",
 va="a8-( a- a- a-) gis-( gis-) | a8-( a- a- a-) a-( a-) | g8-( g- g- g-) g-( g-) | f8-( f- f- f-) e-( e-)",
 vc="d8-( d- d- d- d- d-) | c8-( c- c- c- c- c-) | bes,8-( bes,- bes,- bes,- bes,- bes,-) | a,8-( a,- a,- a,- a,- a,-)")

sec(81, 84, 'The pulse continues under the diminished chords, and grows.',
 v1=B('all'),
 ob1="gis''2. | a''2. | g''4( e''2) | cis''2( e''4)",
 ob2="d''2. | a'4( ees''2) | ees''4( cis''2) | a'2.",
 v2="f'8- f'- f'- f'- f'- f'- | fis'8- fis'- fis'- fis'- fis'- fis'- | g'8- g'- g'- g'- g'- g'- | g'8- g'- g'- g'- g'- g'-",
 va="b8- b- b- b- b- b- | a8- a- a- a- a- a- | b8- b- e'- e'- e'- e'- | e'8- e'- e'- e'- e'- e'-",
 vc="d8- d- d- d- d- d- | cis8- cis- c- c- c- c- | b,8- b,- bes,- bes,- bes,- bes,- | a,8- a,- a,- a,- a,- a,-", cb='=vc', bn="d2. | cis4( c2) | b,4( bes,2) | a,2.")

sec(85, 88, 'The highest violin writing in the piece, for the first violins alone over hammered chords.',
 v1=B('all'),
 v2="a'4 r8 a'8. a'4 | e''4 r8 c''8. c''4 | d''4 r8 d''8. d''4 | cis''4 r8 cis''8. cis''4",
 va="f'4 r8 f'8. f'4 | c'4 r8 e'8. e'4 | f'4 r8 f'8. g'4 | e'4 r8 e'8. e'4",
 ob1="d''4 r8 d''8. f''4 | e''4 r8 e''8. a''4 | f''4 r8 f''8. g''4 | e''4 r8 e''8. e''4",
 ob2="a'4 r8 a'8. a'4 | c''4 r8 c''8. e''4 | bes'4 r8 bes'8. g'4 | a'4 r8 a'8. g'4",
 vc="d8 a, d f a, d | c8 a, c e a, c | bes,8 d bes, f, g, bes, | a,8 cis e cis a,4", cb="d4 r8 d8. d4 | c4 r8 c8. c4 | bes,4 r8 bes,8. g,4 | a,4 r8 a,8. a,4", bn='=cb')

# --- arpeggio section
sec(89, 96, 'Arpeggios, very soft. The top notes of Bach\'s chords become a cantilena for solo oboe.',
 v1=B('arp'), ob1=B('r1'), v2=B('r2'),
 va="a8- a- a- a- a- a- | bes8- bes- bes- bes- a- a- | a8- a- a- a- a- a- | d'8- d'- d'- d'- a- a- | a8- a- a- a- d'- d'- | a8- a- c'- c'- c'- c'- | d'8- d'- d'- d'- bes- bes- | a8- a- a- a- a- a-",
 vc="r4 d2 | d2 e4 | d2 d4 | g,2 a,4 | d4 a, bes, | c4 bes, a, | bes,4 a, g, | a,2.")

sec(97, 104, 'The arpeggios move to the second violins; the firsts and the oboe sing Bach\'s two upper voices as a duet.',
 v2=B('arp'), v1=B('r1'), ob1=B('r2'),
 va="a8- a- a- a- d'- d'- | a8- a- d'- d'- d'- d'- | d'8- d'- g- g- a- a- | d'8- d'- d'- d'- e'- e'- | d'8- d'- a- a- d'- d'- | a8- a- d'- d'- d'- d'- | d'8- d'- d'- d'- e'- e'- | d'8- d'- cis'- cis'- cis'- cis'-",
 vc="d2. | d2. | d4 e f | g4 a2 | d2. | d2. | d2 cis4 | d4 a,2", bn='=vc')

sec(105, 112, 'Chromatic climb: flutes join, the bass broadens.',
 v1=B('arp'), ob1=B('r1'), fl1=B('r1'), ob2=B('r2'), fl2=B('r2'), v2=B('r2'),
 va="a8- a- d'- d'- a- a- | d'8- d'- d'- d'- c'- c'- | f'8- f'- f'- f'- g'- g'- | a'8- a'- e'- e'- e'- e'- | d'8- d'- a- a- a- a- | d'8- d'- e'- e'- e'- e'- | c'8- c'- c'- c'- d'- d'- | b8- b- e'- e'- e'- e'-",
 vc="d4 d d | g,2 a,4 | bes,2 bes,4 | a,4 a,2 | d4 d2 | d4 d e | f4 fis g | gis4 a2", cb='=vc', bn='=vc')

sec(113, 120, 'The height of Part I: both violins in arpeggios, cellos leaping in octaves, all woodwind.',
 v1=B('arp'), v2=B('arp'), ob1=B('r1'), fl1=B('r1'), ob2=B('r2'), fl2=B('r2'),
 va="f'8 f' f' f' f' f' | e'8 e' e' e' e' e' | a'8 a' g' g' g' g' | g'8 g' d' d' e' e' | a'8 a' a' a' g' g' | g'8 g' g' g' f' f' | f'8 f' g' g' f' f' | e'8 e' e' e' e' e'",
 vc="d8 d' bes, bes a, a | gis,8 gis a, a g, g | fis,8 fis g, g f, f | e,8 e f, f e, e | d8 d' a, a b, b | c8 c' g, g a, a | bes,8 bes bes, bes a, a | gis,8 gis a, a a, a",
 cb="d4 bes, a, | gis,4 a, g, | fis4 g f | e4 f e | d4 a, b, | c4 g, a, | bes,4 bes, a, | gis,4 a,2", bn="d4 bes, a, | gis,4 a, g, | fis4 g f | e4 f e | d4 a, b, | c4 g, a, | bes,4 bes, a, | gis,4 a,2")

sec(121, 125, 'Accompanied recitative: the violin alone, the orchestra strikes the ground and is silent.',
 v1=B('all'),
 v2="a'4 r2 | g'4 r2 | f'4 r2 | e'4 r e' | f'4 r g'", va="f'4 r2 | e'4 r2 | d'4 r2 | cis'4 r a | a4 r d'",
 vc="d4 r2 | c4 r2 | bes,4 r2 | a,4 g, a, | d4 r bes,", cb='=vc')

sec(126, 128, 'The theme returns: the last and strongest outcry of Part I.',
 v1="e''4 e''4. e''8 | f''4 d''4. d''8 | bes''4 a'' g''",
 v2="bes'4( a'2) | f'4 f'4. f'8 | d''4 d'' cis''", va="g'4 g'2 | a'4 d'4. d'8 | g'4 f' e'",
 vc="d4( cis2) | d4( bes,2) | g,4 a, a,", cb='=vc', bn='=vc', ob1='=v1', fl1='=v1', ob2='=v2', fl2='=v2')

sec(129, 132, 'Letting go. With each broken phrase another group falls silent: flutes, then oboes, bassoons and violone, until only strings are left.',
 v1="g''4 fis'' r8 f''8 | f''4 e'' r8 ees''8 | ees''4 d'' r8 d''8 | r8 d''8( cis''4.) d''8",
 v2="d''4 d'' r | d''4 c'' r | c''4 bes' r | r4 e'2", va="d'4 d' r | g'4 g' r | f'4 f' r | r4 a2",
 vc="d4 d c8 r | b,4 c bes,8 r | a,4 bes, a,8 r | gis,4( a,2)",
 cb="d4 d c8 r | b,4 c bes,8 r | R | R", bn="d4 d c8 r | b,4 c bes,8 r | R | R",
 fl1="g''4 fis'' r | R | R | R", fl2="a'4 a' r | R | R | R",
 ob1="g''4 fis'' r8 f''8 | f''4 e'' r | R | R", ob2="d''4 d'' r | d''4 c'' r | R | R")

# ======================================================================= II. D MAJOR
sec(133, 140, 'D major. Muted strings. Only the melody moves; everything beneath it has stopped struggling and simply holds.',
 v1="d''4( fis'4.) g'8( | e'4) fis'4.( g'16 a' | d'4) e'4.( fis'16 g' | fis'8 e') e'4.( a'8 | fis'4) b'8( a' g' fis' | e'4) fis'16( g' a' g' fis'8 e' | d'4) e'8( g'16 fis' e'8 d' | cis''8 d'') e'4.( a'8)",
 v2="fis'4( d'2) | e'4( cis'2) | b2. | d'8( cis' a2) | d'4( fis' d') | e'4( cis'2) | b2. | g'8( fis' cis'2)",
 va="a2.~ | a2. | fis4( d'2) | a4( e2) | a2.~ | a2. | fis4( d'2) | a2( g4)",
 vc="d2. | cis4( a,2) | b,4( g,2) | a,4( cis2) | d2. | cis8( b, a,2) | b,8( a, g,2) | a,2.",
 cb="d2. | R | R | R | d2. | R | R | R")

sec(141, 148, 'One flute joins, and the held harmony begins to breathe; the bass wakes last, in the tenor.',
 v1="fis'8( e' d' e' fis' gis') | a'8( b' cis'' d'' b' cis'') | d''8( fis'' e'' d'' cis'' b') | a'8( b' cis'' d'' e'' cis'') | d''4( fis''4.) fis''8( | e''4) a''4.( g''8) | fis''8( e'' g'' fis'' b'' a'') | g''8( fis'') e''2",
 fl1="R | a'8( b' cis'' d'' b' cis'') | d''8( fis'' e'' d'' cis'' b') | a'8( b' cis'' d'' e'' cis'') | d''4( fis''4.) fis''8( | e''4) a''4.( g''8) | fis''8( e'' g'' fis'' b'' a'') | g''8( fis'') e''2",
 v2="d'2. | e'2( g'4) | fis'4( b'4. g'8) | fis'8( d' e' fis' g' e') | fis'8( d' d''2) | cis''2. | a'4( d''4) d''8( b') | cis''8( d'') d''4( cis'')",
 va="a4( b2) | a2( e'4) | d'4( g'4. d'8) | d'4( a2) | a4( a'2) | e'2. | a'4( fis' g') | a'2( g'4)",
 vc="d2. | cis4( a,2) | b,4( g,2) | a,2. | d4 d8( e fis g) | a8( b cis' a b cis') | d'8( cis' b a g fis) | e8( d) a,2",
 cb="d2. | R | R | R | d2. | a,2. | d4 b, g, | a,4 a,2",
 bn="R | R | R | R | d4 d8( e fis g) | a8( b cis' a b cis') | d'8( cis' b a g fis) | e8( d) a,2")

sec(149, 152, 'Sixteenths pass from violins to violas and back; the three repeated notes are first heard here.',
 v1="d''16( cis'' b' a') gis'( b' d'' fis'') e''8 e''8 | e''8 r r4 r8 e''8 | d''8 r r4 r8 d''8 | cis''16( b' a' b') cis''( e'' g'' b'') a''( g'' fis'' e'')",
 v2="fis'8 r r4 r8 b'8 | cis''8 r r4 r8 fis' | fis'8 r r4 r8 e' | e'8 r e' r cis' r",
 va="a8 r r4 r8 gis' | cis'16( d' cis' b) a( cis' e' g') fis'8 cis' | b16( cis' d' b) g( b d' fis') e'8 d' | a8 r a r a r",
 ob1="R | e''8 r e''16. e''. e''8 r4 | d''8 r d''16. d''. d''8 r4 | R",
 ob2="R | a'8 r cis''16. cis''. cis''8 r4 | b'8 r b'16. b'. b'8 r4 | R",
 vc="d4 r r8 d | cis8 r a,4 r8 ais, | b,8 r g,4 r8 gis, | a,8 r a, r a, r", bn='=vc')

sec(153, 156, 'Falling arpeggios; inner strings take up the repeated-note figure.',
 v1=B('all'),
 v2="r4 a'16. a'. a'8. r4 | r4 e'16. e'. e'8. r4 | r4 e'16. e'. e'8. r4 | r4 cis'16. cis'. cis'8. r4",
 va="r4 fis'16. fis'. fis'8. r4 | r4 cis'16. cis'. cis'8. r4 | r4 d'16. d'. d'8. r4 | r4 a16. a. a8. r4",
 vc="d4 r d | cis4 r cis | b,4 r gis, | a,4 r a,", cb='=vc')

sec(157, 160, 'Rising arpeggios; the horns enter softly with it.',
 v1=B('all'),
 v2="a'8. a'. a'. a'. a'. a'. | a'8. a'. a'. a'. a'. a'. | fis'8. fis'. fis'. fis'. fis'. fis'. | a'8. a'. a'. a'. a'. a'.",
 va="fis'8. fis'. fis'. fis'. fis'. fis'. | e'8. e'. e'. e'. e'. e'. | d'8. d'. d'. d'. d'. d'. | cis'8. cis'. cis'. cis'. cis'. cis'.",
 hn1="r4 fis'16. fis'. fis'8 fis'4 | r4 a'16. a'. a'8 a'4 | r4 fis'16. fis'. fis'8 fis'4 | r4 a'16. a'. a'8 a'4",
 hn2="r4 d'16. d'. d'8 d'4 | r4 e'16. e'. e'8 e'4 | r4 d'16. d'. d'8 d'4 | r4 e'16. e'. e'8 e'4",
 vc="d4 d d | a,4 cis a, | b,4 b, d | a,4 a, a,", cb="d4 d d | a,4 a, a, | b,4 b, b, | a,4 a, a,", bn='=cb')

sec(161, 164, 'The repeated notes are Bach\'s own; horns sound them with the violins, strings answer a beat later.',
 v1=B('all'),
 hn1="r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4",
 hn2="r8 a16 a a8 r r4 | r8 a16 a a8 r r4 | r8 a16 a a8 r r4 | r8 a16 a a8 r r4",
 v2="r4 r8 a'16 a' a'8 r | r4 r8 e'16 e' e'8 r | r4 r8 fis'16 fis' e'8 r | r4 r8 e'16 e' e'8 r",
 va="r4 r8 fis'16 fis' fis'8 r | r4 r8 cis'16 cis' cis'8 r | r4 r8 d'16 d' d'8 r | r4 r8 cis'16 cis' cis'8 r",
 vc="d4 r d | cis4 r cis | b,4 r e | a,4 r a,", cb='=vc', bn='=vc')

sec(165, 168, 'Second trumpet and drum join the figure, quietly; oboes recall the falling sighs, now in the major.',
 v1=B('v1'), v2=B('v4'),
 ob1="fis''4.( e''8 d''4) | e''4.( d''8 cis''4) | d''4.( cis''8 b'4) | cis''2.",
 ob2="a'2. | a'2. | fis'2( gis'4) | a'2.",
 hn1="r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4",
 hn2="r8 a16 a a8 r r4 | r8 a16 a a8 r r4 | r8 a16 a a8 r r4 | r8 a16 a a8 r r4",
 tp2="r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4 | r8 a'16 a' a'8 r r4",
 timp="r8 a,16 a, a,8 r r4 | r8 a,16 a, a,8 r r4 | r8 a,16 a, a,8 r r4 | r8 a,16 a, a,8 r r4",
 va="r4 r8 fis'16 fis' fis'8 r | r4 r8 e'16 e' e'8 r | r4 r8 d'16 d' d'8 r | r4 r8 e'16 e' e'8 r",
 vc="d4 r d | cis4 r cis | b,4 r e | a,4 r a,", cb='=vc', bn='=vc')

sec(169, 172, 'Trumpets and drums in full; everyone now has the repeated notes.',
 v1=B('v1'),
 v2="d''16 a a a a d'' d'' d'' d'' a' a' d'' | cis''16 a a a a cis'' cis'' cis'' cis'' a' a' cis'' | gis'16 a a a a b' b' b' b' d'' d'' d'' | cis''16 a a a a a' a' a' b' b' cis'' cis''",
 va="a8 d'16 d' d'8 d' fis' fis' | a8 e'16 e' e'8 e' e' e' | b8 e'16 e' e'8 e' b b | e'8 e'16 e' e'8 e' g' g'",
 fl1="a''4 d''' a'' | a''4 cis''' a'' | gis''4 b'' b'' | a''4 cis''' cis'''",
 fl2="fis''4 a'' fis'' | e''4 a'' e'' | e''4 gis'' gis'' | a''4 a'' g''", ob1='=fl2',
 ob2="a'4 d'' d'' | cis''4 e'' cis'' | b'4 d'' d'' | cis''4 e'' e''",
 hn1="a'2. | a'2. | e''2. | e''2.", hn2="d'2. | e'2. | e'2. | a'2.",
 tp1="r8 d''16 d'' d''8 d''16 d'' fis''8 r | r8 e''16 e'' e''8 e''16 e'' e''8 r | r8 e''16 e'' e''8 e''16 e'' d''8 r | r8 e''16 e'' e''8 e''16 e'' g''8 r",
 tp2="r8 a'16 a' a'8 a'16 a' d''8 r | r8 a'16 a' a'8 a'16 a' a'8 r | R | r8 a'16 a' a'8 a'16 a' e''8 r",
 timp="r8 d16 d d8 d16 d d8 r | r8 a,16 a, a,8 a,16 a, a,8 r | R | r8 a,16 a, a,8 a,16 a, a,8 r",
 vc="d8 d16 d d8 d d, d | a,8 a,16 a, a,8 a, cis a, | e8 e16 e e8 e e e | a,8 a,16 a, a,8 a, a, cis", cb="d8 d16 d d8 d d d | a,8 a,16 a, a,8 a, a, a, | e8 e16 e e8 e e e | a,8 a,16 a, a,8 a, a, a,", bn='=vc')

sec(173, 176, 'Over a hammered pedal D the upper parts climb to the first crown.',
 v1="fis''16 d' d' d' d' a' a' a' b' b' cis'' cis'' | d''16 d' d' d' d' d''' d''' d''' d''' c''' c''' c''' | b''16 d' d' d' d' b'' b'' b'' cis''' d''' d''' d''' | g''16 g'' g'' g'' fis'' fis'' fis'' fis'' e'' e'' e'' e''",
 v2="d''16 d' d' d' d' a' a' a' a' g' g' g' | fis'16 d' d' d' d' d'' d'' d'' e'' e'' fis'' fis'' | g''16 d' d' d' d' g'' g'' g'' g'' fis'' fis'' fis'' | fis''16 e'' e'' e'' e'' d'' d'' d'' d'' cis'' cis'' cis''",
 va="a8 d'16 d' d'8 fis' g' g' | fis'8 d'16 d' d'8 fis' a' fis' | g'8 d'16 d' d'8 g' a' a' | b'8 b' r16 fis' fis' fis' g' a' a' a'",
 fl1="fis''4 a''4. a''8 | fis''4 d'''4 c''' | b''4 b''4. d'''8 | g''4 fis'' e''",
 fl2="d''4 fis''4 g'' | d''4 a''4 a'' | g''4 g'' fis'' | e''4 d'' cis''",
 ob1="fis''4 a'4. cis''8 | d''4 d''4. fis''8 | g''4 g'' fis'' | g''4 fis'' e''",
 ob2="d''4 fis'4 g' | a'4 fis'4 a' | d''4 d'' d'' | e''4 d'' cis''",
 hn1="d''2. | d''2. | d''2. | e''4 d'' e''", hn2="d'2. | d'2. | d'2. | e'4 d' e'",
 tp1="r16 d'' d'' d'' d''8 r r4 | r16 d'' d'' d'' d''8 r fis''4 | r16 d'' d'' d'' d''8 r fis''4 | g''4 fis'' e''",
 tp2="r16 d' d' d' d'8 r r4 | r16 d' d' d' d'8 r d''4 | r16 d' d' d' d'8 r d''4 | e''4 d'' a'",
 timp="r16 d d d d8 r r4 | r16 d d d d8 r d4 | r16 d d d d8 r d4 | r4 d a,",
 vc="d8 d16 d d8 d d d | d8 d16 d d8 d d d | d8 d16 d d8 d d d | g4 d8 d a,4", cb='=vc', bn='=vc')

sec(177, 184, 'Instead of more brass: a chorale for woodwind and horns alone. Strings are silent.',
 ob1="fis''4 fis''4. fis''8 | fis''8( e'') e''4. e''8 | e''8( d'') c''4. c''8 | c''8( b') r b''( a'' g'') | fis''4 fis''4. fis''8 | e''4 e''4. e''8 | a''8( fis'' b'' a'' g'' fis'') | e''8( d'') cis''4. d''8",
 fl1='=ob1',
 ob2="d''4 d''4. d''8 | a'4 a'4 fis'8( cis'') | b'4 a'4. a'8 | g'4 cis''8( a' b' cis'') | d''4 d''4. d''8 | d''4 cis''4. cis''8 | c''8( d'' d'' c'' b' a') | g'8( fis') e'2",
 fl2='=ob2',
 hn1="a'4 a'4. a'8 | a'4 a'4 r | fis'4 fis'4. fis'8 | d''4 r2 | a'4 a'4. a'8 | r4 a'4. a'8 | a'4 d'4 r | r4 a'4. a'8",
 hn2="d'4 d'4. d'8 | d'4 e'4 d'8 r | d'4 d'4. d'8 | d'4 r2 | fis'4 d'4. d'8 | r4 e'4. e'8 | d'4 d'4 r | r4 e'4. e'8",
 bn="d4 d4. d8 | d4 d8( cis b, ais,) | b,4 b,8( a, g, fis,) | g,4 r8 g( fis e) | d8( fis b a g fis) | g8( e a g fis e) | fis8( d) g,2 | r4 a,2")

sec(185, 188, 'The strings return beneath a single flute, which has a new line of its own.',
 v1="d''4 a'4. a'8 | a'4 a'4. a'8 | b'4 b'4. b'8 | cis''8( d'') d''4. cis''8",
 v2="fis'4 fis'4. fis'8 | fis'4 fis'4. fis'8 | g'4 g'4. g'8 | g'8( fis' e' d') e'4",
 va="a4 d'4. d'8 | d'4 d'4. d'8 | d'4 e'4. e'8 | e'8( d') a2",
 vc="a,4 d4. d8 | c4 c2 | b,4 e2 | a,4 a,2",
 fl1="r4 r8 a''( fis'' d'') | a''8( g'' fis'' e'' d'' c'') | d''4 r8 b''( g'' e'') | a''4( fis'' e'')")

sec(189, 192, 'Oboes and horns join; the flute keeps its line.',
 v1="d''4 fis''4. fis''8 | fis''4 fis''4. fis''8 | fis''4 e''4. e''8 | e''8( d'') d''4. cis''8", ob1='=v1',
 v2="fis'4 d''4. d''8 | a'4 a'4. a'8 | g'4 a'4. a'8 | a'4 a' g'", ob2='=v2',
 va="a'4 a'4. a'8 | d'4 d'4. d'8 | d'4 g'4. g'8 | fis'4 e'8( fis') e'4",
 vc="d4 d4. d8 | c4 c4. c8 | b,4 cis4. cis8 | d4 a,4. a,8", cb='=vc', bn='=vc',
 fl1="d''8( fis'' a'' d''') a''4 | a''8( c''' d''' c''' a'' fis'') | d''4 r8 cis'''( b'' a'') | fis''4 a''4( g'')",
 hn1="a'4 a'4. a'8 | a'4 a'4. a'8 | d''4 e''4. e''8 | a'4 a'4. a'8", hn2="d'4 d'4. d'8 | d'4 d'4. d'8 | d'4 a'4. a'8 | fis'4 fis' e'")

sec(193, 200, 'One long crescendo; trumpets and drums hold back until bar 197.',
 v1="d''4 fis''4. fis''8 | g''4 a''4. a''8 | b''4 b''4. b''8 | cis'''8( d''') d'''4 cis''' | d'''4 d'''4. d'''8 | cis'''4 c'''4. c'''8 | b''4 e''4. e''8 | e''8( fis'' g'' b'' a'' g'')",
 fl1='=v1', ob1='=v1',
 v2="a'4 d''4. d''8 | d''4 d''4. d''8 | d''4 e''4. e''8 | e''8( fis'') e''2 | fis''4 fis''4. fis''8 | e''4 fis''4. fis''8 | g''8( d'') d''4. d''8 | d''4 cis''4. cis''8",
 fl2='=v2', ob2='=v2',
 va="a4 a'4. a'8 | g'4 d'4. d'8 | g'4 b'4. b'8 | a'4 a'4. a'8 | a'4 a'4. a'8 | a'4 a'4. a'8 | g'4 b'4. b'8 | a'4 e'4. e'8",
 vc="fis8( e) d4. d8 | e4 fis4. fis8 | g4 gis4. gis8 | a4 a,4. a,8 | d4 d4. d8 | a,4 d4. d8 | g4 gis4. gis8 | a4 a,4. a,8", cb='=vc', bn='=vc',
 hn1="a'4 a'4. a'8 | e''4 d''4. d''8 | d''4 e''4. e''8 | e''4 e''4. e''8 | d''4 d''4. d''8 | e''4 d''4. d''8 | d''4 e''4. e''8 | d''4 e''4. e''8",
 hn2="d'4 d'4. d'8 | r4 d'4. d'8 | d'4 e'4. e'8 | a'4 a'4. a'8 | d'4 d'4. d'8 | a'4 fis'4. fis'8 | d'4 e'4. e'8 | a'4 a'4. a'8",
 tp1="R | R | R | R | fis''4 fis''4. fis''8 | e''4 fis''4. fis''8 | g''4 e''4. e''8 | fis''4 e''4. e''8",
 tp2="R | R | R | R | d''4 d''4. d''8 | a'4 d''4. d''8 | d''4 d''4. d''8 | d''4 a'4. a'8",
 timp="R | R | R | R | d4 d4. d8 | a,4 d4. d8 | R | a,4 a,4. a,8")

sec(201, 208, 'The great crown: arpeggios in all the violins, chords in the winds, fanfares on the figure of bar 161.',
 v1=B('arp'), v2=B('arp'), ob1=B('r1'), fl1=B('r1'), ob2=B('r2'), fl2=B('r2'),
 va="fis'8 fis' a' a' fis' fis' | d'8 d' d' d' d' d' | b8 b e' e' e' e' | e'8 e' e' e' e' e' | d'8 d' d' d' d' d' | b8 b e' e' e' e' | e'8 e' e' e' e' e' | fis'8 e' e' e' e' e'",
 vc="d4 d cis | b,4 b, a, | g,4 g, g, | gis,4 a, a, | d4 d d | g,4 g, gis, | a,4 a, ais, | b,8 g, a,2", cb="d4 d cis | b,4 b, a, | g,4 g, g, | gis,4 a, a, | d4 d d | g,4 g, gis, | a,4 a, ais, | b,8 g, a,2", bn='=vc',
 hn1="d''2( a'4) | fis'2. | e''2. | d''4 e''2 | d''2. | d''4 e''2 | e''2. | r4 e''2",
 hn2="d'2( fis'4) | d'2. | e'2. | e'4 a'2 | d'2. | d'4 e'2 | a'2( e'4) | r4 e'2",
 tp1="fis''8 fis''16 fis'' fis''4 fis'' | fis''8 fis''16 fis'' fis''4 fis'' | e''4 a''8 a''16 a'' a''4 | d''4 e'' g'' | g''4 fis''8 fis''16 fis'' fis''4 | fis''4 e'' e'' | e''8 e''16 e'' e''4 e'' | d''8 r e''4. d''8",
 tp2="a'8 a'16 a' a'4 a' | d''8 d''16 d'' d''4 d'' | r4 e''8 e''16 e'' e''4 | r4 a' e'' | d''4 d''8 d''16 d'' d''4 | d''4 e'' d'' | a'8 a'16 a' a'4 r | r4 a'4. a'8",
 timp="d8 d16 d d4 r | R | R | r4 a, a, | d8 d16 d d4 d | R | a,8 a,16 a, a,4 r | r4 a,8 a,16 a, a,4")

# ======================================================================= III. D MINOR
sec(209, 212, 'D minor again, at once and quietly. Strings only.',
 v1="d''4 bes'4. bes'8 | bes'8. e''16( bes' g' a' e') c'8 a' | a'8. d''16( a' fis' g' d') bes8 g' | g'8. e''16( cis'' a' bes' g') cis'8 a'",
 v2="a'4 f'4. f'8 | g'4 g'8 r r e' | fis'4 fis'8 r r g' | e'4 e'8 r r e'",
 va="f'4 d'4. d'8 | e'4 e'8 r r c' | d'4 d'8 r r d' | cis'4 cis'8 r r a",
 vc="d4 d4. d8 | c4 c8 r r c | bes,4 bes,8 r r bes, | a,4 a,8 r r cis")

sec(213, 216, 'An oboe enters above the accompaniment and joins the violins at the cadence.',
 v1=B('v1'),
 ob1="r4 r d''4~ | d''4 ees''2 | ees''8.( d''16) bes'2 | cis''8( d'') d''4( cis'')",
 v2="a4 a2 | d'4 bes c' | f'4 g'2 | g'8( f') e'2",
 va="f4 f2 | bes4 g a | bes4 d'2 | a8( d') a2",
 vc="d4 d8( a, d f) | g4 g f | bes,4 bes,2 | a,8( g,) a,2", bn='=vc')

sec(217, 220, 'First violins over a slowly rising bass, inner strings off the beat.',
 v1=B('all'),
 v2="r8 f'8. r f'. r f'. | r8 g'8. r g'. r g'. | r8 a'8. r a'. r a'. | r8 g'8. r g'. r e'.",
 va="r8 a8. r a. r a. | r8 cis'8. r cis'. r cis'. | r8 d'8. r d'. r d'. | r8 bes8. r bes. r cis'.",
 vc="d4 d d | e4 e e | f4 f f | g4 g a")

sec(221, 224, 'The flutes\' sighs from bar 49 return over the falling sequence in the second violins.',
 v2=B('all'),
 fl1="f''4.( e''8 d''4) | e''4.( d''8 c''4) | d''4.( c''8 bes'4) | a'2( g'4)",
 fl2="d''2( b'4) | c''2( a'4) | bes'2( g'4) | f'4( e'2)",
 va="f'2( d'4) | e'2( c'4) | d'2( cis'4) | d'4( cis'2)",
 vc="d2 b,4 | c2 a,4 | bes,2 g,4 | a,4 a,2", bn='=vc')

sec(225, 228, 'Scales again, both violins, with the dotted chords of bar 65.',
 v1=B('all'), v2=B('all'),
 ob1="d''4 r8. d''16 d''4 | c''4 r8. c''16 c''4 | bes'4 r8. bes'16 bes'4 | a'4 r8. a'16 cis''4",
 ob2="a'4 r8. a'16 g'4 | g'4 r8. g'16 f'4 | f'4 r8. g'16 g'4 | e'4 r8. e'16 g'4",
 va="f'4 r8. f'16 d'4 | e'4 r8. e'16 c'4 | d'4 r8. d'16 e'4 | cis'4 r8. cis'16 e'4",
 vc="d4 r8. d16 bes,4 | c4 r8. c16 a,4 | bes,4 r8. g,16 e4 | a,4 r8. a,16 a,4", cb='=vc', bn='=vc')

sec(229, 232, 'The long A. Horns hold it, barely audible, inside the violin\'s repeated notes; an oboe sings the moving voice.',
 v1=B('all'),
 ob1="d'8( a' bes' a' g' f') | e'8( bes' a' g' f' e') | d'8( a' g' f' e' d') | e'8( f' g' bes' a' g')",
 hn1="a'2.~ | a'2. | R | a'2.", hn2="a2.~ | a2. | R | a2.",
 va="f2. | g2. | g2. | e2.",
 vc="d2. | c2. | bes,2. | a,2.")

sec(233, 236, 'The moving voice turns chromatic: second violins, with a flute an octave above, climbing.',
 v1=B('all'),
 v2="f'8( a' gis' g' fis' f') | e'8( g' fis' f' e' ees') | d'8( e' f' fis' g' gis') | a8( b c' cis' d' e')",
 fl1="f''8( a'' gis'' g'' fis'' f'') | e''8( g'' fis'' f'' e'' ees'') | d''8( e'' f'' fis'' g'' gis'') | a''8( b'' c''' cis''' d''' e''')",
 va="f2. | c'2. | d'2. | e'2.",
 vc="d2. | c2. | bes,2. | a,2.", cb='=vc',
 hn1="a'2.~ | a'2. | R | a'2.", hn2="a2.~ | a2. | R | a2.",
 timp="R | R | R | a,8 a, a, a, a, a,")

sec(237, 240, 'Two moving voices in thirds and sixths, oboe and second violin; bass in motion again.',
 v1=B('all'),
 ob1="d''8( c'' bes' bes' bes' bes') | bes'8( bes' a' a' a' a') | a'8( a' g' g' g' g') | g'8( e' a' g' f' e')",
 fl1="d'''8( c''' bes''4.) bes''8 | bes''4( a''4.) a''8 | a''4( g''4.) g''8 | g''8( e'' a'' g'' f'' e'')",
 v2="f'8( d' g' f' e' d') | e'8( c' f' e' d' c') | d'8( b e' d' cis' b) | cis'8( cis' cis' a b cis')",
 va="a4 d'2 | c'4 c' f' | a4 b a | e4 e a",
 vc="d4 g, g, | c4 a, d | f4 e a, | a,8 a g e d cis", cb="d4 g, g, | c4 a, d | f4 e a, | a,2.", bn='=vc')

sec(241, 244, 'Triplets; the accompaniment pulses and the bass climbs by step to the dominant.',
 v1=B('all'),
 ob1="d''4 d'' d'' | c''4 c'' c'' | bes'4 bes' bes' | cis''8 d'' e'' d'' d'' cis''",
 ob2="a'4 a' g' | g'4 g' f' | f'4 f' ees' | g'8 a' a' b' a' g'",
 v2="a'8 a' a' a' g' g' | g'8 g' g' g' f' f' | f'8 f' f' f' ees' ees' | g'8 a' a' b' a' g'",
 va="f'8 f' f' f' d' d' | e'8 e' e' e' c' c' | d'8 d' d' d' bes bes | a8 a a d' d' cis'",
 vc="d8 d d d bes, bes, | c8 c c c a, a, | bes,8 bes, bes, bes, g, g, | e8 f g gis a a,", cb='=vc', bn='=vc')

sec(245, 248, 'The last run-up. In bar 248 the orchestra stops; violins alone over a drum.',
 v1=B('all'), v2=B('all'),
 fl1="a''4 a'' bes'' | g''4 g'' a'' | f''4 f'' e'' | a''4 r2",
 fl2="f''4 f'' d'' | e''4 e'' c'' | d''4 d'' cis'' | e''4 r2", ob1='=fl2',
 ob2="a'4 a' bes' | g'4 g' a' | f'4 f' e' | a'4 r2",
 va="f'4 f' g' | e'4 e' f' | d'4 d' e' | cis'4 r2",
 vc="d4 d g, | c4 c f, | bes,4 bes, g, | a,4 r2", cb="d4 d g | c4 c f | bes,4 bes, g, | a,4 r2", bn="d4 d g, | c4 c f, | bes,4 bes, g, | a,4 r2",
 timp="R | R | R | a,8 r a,16 a, a, a, a, a, a, a,")

sec(249, 252, 'The theme for the last time, with horns, trumpets and drums on the open notes of D minor.',
 v1="d'8 r a'4. a'8 | e''4 e''4. e''8 | f''4 d''4. c''8 | bes'4 a' g'16( f' e' f')", ob1="r4 a'4. a'8 | e''4 e''4. e''8 | f''4 d''4. c''8 | bes'4 a' g'16( f' e' f')", fl1='=ob1',
 v2="r4 f'4. f'8 | bes'4( a'2) | f'4 f'4. f'8 | g'4 f' e'", ob2='=v2', fl2='=v2',
 va="r4 d'4. d'8 | g'4 g'2 | a'4 d'4. d'8 | d'4 d' a",
 vc="r4 d2 | d4( cis2) | d4( bes,2) | g,4 a, cis", cb='=vc', bn='=vc',
 hn1="r4 a'4. a'8 | r4 a'4. a'8 | a'4 d''4. d''8 | d''4 a' a'", hn2="r4 d'4. d'8 | d'4 e'4. e'8 | d'4 d'4. d'8 | d'4 d' e'",
 tp1="r4 d''4. d''8 | d''4 e''4. e''8 | d''4 d''4. d''8 | d''4 d'' e''", tp2="r4 a'4. a'8 | r4 a'4. a'8 | a'4 d''4. d''8 | d''4 a' a'",
 timp="r4 d4. d8 | d4 a,4. a,8 | d4 d4. d8 | r4 a, a,")

sec(253, 257, 'And the orchestra falls away. Strings carry the last descent to a bare D.',
 v1="g'16( e' f' d') bes'4 a' | d''4 c'' bes' | cis'16( e' g' bes') a'( g' e'' g') f'4 | r8 e'8 e'4. d'8 | d'2.",
 v2="d'4 f' fis' | g'4 fis' g' | e'4 e' d' | d'4 cis'2 | d'2.",
 va="a4 bes d' | d'4 d' d' | a4 cis' a | bes4 a2 | d'2.",
 vc="d4 d c | bes,4 a, g, | a,4 a, d | g,4 a,2 | d2.",
 cb="d4 d c | bes,4 a, g, | a,4 a, d | g,4 a,2 | d2.", bn="R | R | r2 d4 | g,4 a,2 | d2.",
 ob1="R | R | R | R | d'2.", fl1="R | R | R | R | d'2.",
 hn1="R | R | R | r4 a'2 | d'2.", hn2="R | R | R | r4 a2 | d2.",
 timp="R | R | R | r4 a,8 a, a, a, | d2.")

# ======================================================================= dynamics, tempo, marks
# (bar, beat): mark or {'*': ..., inst: ...};  '<' and '>' open a hairpin, ended by the next mark
DYN = [
 ((1,1),'f'), ((9,1),{'*':'p','ob1':'mf','bn':'mp'}), ((13,1),{'*':'p','v2':'mp','va':'mp'}), ((15,1),'<'), ((17,1),'mp'),
 ((19,1),'>'), ((21,1),'mp'), ((22,1),'<'), ((24,1),'f'),
 ((25,1),{'*':'mp','v1':'mf'}), ((29,1),{'*':'mp','v1':'mf'}), ((31,1),'<'), ((32,1),'mf'),
 ((33,1),{'*':'p','v1':'mp'}), ((37,1),{'*':'mp','v1':'mf'}), ((39,1),'>'), ((41,1),{'*':'p','ob1':'mf','v2':'mp'}), ((43,1),'<'),
 ((45,1),'mf'), ((48,1),'>'), ((49,1),{'*':'p','vc':'mf','cb':'mp','fl1':'mp','fl2':'mp'}), ((53,1),{'*':'mp','v1':'mf','ob1':'mf','ob2':'mf'}), ((55,1),'<'), ((56,1),'mf'),
 ((57,1),{'*':'p','ob1':'mf','v2':'mp'}), ((61,1),'mp'), ((63,1),'<'), ((65,1),{'*':'mf','v1':'f'}), ((69,1),'mf'), ((70,1),'<'), ((73,1),'mf'), ((75,1),'<'), ((76,1),'f'),
 ((77,1),{'*':'pp','v1':'p'}), ((80,1),'<'), ((81,1),'p'), ((82,1),'<'), ((85,1),'mf'), ((87,1),'<'), ((88,1),'f'), ((88,3),'>'),
 ((89,1),{'*':'pp','ob1':'mf'}), ((93,1),'<'), ((95,1),{'*':'p','ob1':'mf'}), ((96,1),'>'), ((97,1),{'*':'p','v1':'mp','ob1':'mf'}), ((101,1),'<'), ((104,1),'mp'),
 ((105,1),'mp'), ((108,1),'<'), ((113,1),'f'), ((116,1),'>'), ((117,1),'mf'), ((119,1),'>'), ((121,1),{'*':'mf','v1':'f'}), ((125,1),'<'), ((126,1),'ff'),
 ((129,1),'f'), ((130,1),'mf'), ((131,1),'mp'), ((132,1),'p'), ((132,2),'>'),
 ((133,1),{'*':'pp','v1':'p','cb':'p'}), ((139,1),'<'), ((140,2),'>'), ((141,1),{'*':'pp','v1':'p','fl1':'p','cb':'p'}), ((143,1),'<'), ((145,1),{'*':'p','v1':'mp','fl1':'mp'}), ((149,1),'mp'),
 ((153,1),{'*':'mp','v1':'mf'}), ((157,1),{'*':'mp','v1':'mf'}), ((159,1),'<'), ((161,1),{'*':'mp','v1':'mf'}), ((165,1),{'*':'mp','v1':'mf','v2':'mf','tp2':'p','timp':'p'}), ((167,1),'<'),
 ((169,1),'mf'), ((172,1),'<'), ((173,1),'f'), ((176,3),'>'),
 ((177,1),'mp'), ((181,1),'mf'), ((183,1),'>'), ((185,1),{'*':'p','fl1':'mf'}), ((189,1),{'*':'mp','fl1':'mf'}), ((191,1),'<'), ((193,1),'mf'), ((195,1),'<'), ((197,1),'f'), ((199,1),'<'),
 ((201,1),'ff'), ((208,1),'>'),
 ((209,1),'p'), ((213,1),{'*':'p','ob1':'mp','v1':'mp'}), ((215,1),'<'), ((216,1),'>'), ((217,1),{'*':'p','v1':'mp'}), ((219,1),'<'), ((221,1),{'*':'p','v2':'mp','fl1':'mf','fl2':'mf'}), ((223,1),'<'),
 ((225,1),'mf'), ((228,1),'>'), ((229,1),{'*':'pp','ob1':'mp'}), ((233,1),{'*':'pp','v2':'mp','fl1':'mp'}), ((235,1),'<'), ((237,1),{'*':'mf','v1':'mp'}), ((239,1),'>'),
 ((241,1),{'*':'mp','v1':'mf'}), ((243,1),'<'), ((245,1),'mf'), ((247,1),'<'), ((248,1),{'*':'f','timp':'p'}), ((248,2),'<'), ((249,1),'f'), ((252,3),'>'),
 ((253,1),'mf'), ((254,1),'>'), ((255,1),'p'), ((256,1),'>'), ((257,1),'pp'),
]
MARKS = [
 (1, r'\tempo "Ciaccona" 4 = 58'), (9, None), (25, None), (49, None), (57, None), (77, None), (89, None), (105, None),
 (121, r'\tempo "quasi recitativo"'), (126, r'\tempo "a tempo"'), (133, r'\bar "||" \tempo "Dolce, con sordini" 4 = 48'), (149, r'\tempo "poco a poco a tempo, senza sordini" 4 = 53'), (161, r'\tempo 4 = 58'), (177, None), (185, None), (201, r'\tempo "Largamente" 4 = 54'),
 (209, r'\bar "||" \tempo "Tempo I, sotto voce" 4 = 54'), (217, r'\tempo 4 = 58'), (229, None), (241, None), (249, r'\tempo "Largamente" 4 = 52'),
]
TEXT = {('ob1',9):'solo', ('v2',13):'cantabile', ('ob1',41):'solo, cantabile', ('vc',49):'in evidenza', ('ob1',89):'solo, dolce', ('v1',121):'solo o tutti', ('v1',133):'sotto voce', ('fl1',185):'solo', ('hn1',229):'come da lontano', ('ob1',177):'corale'}
