"""Extract Bach's four notated voices from the Mutopia LilyPond source into events/v1..v4.ev.

Runs convert-ly on a temporary copy of ../../source/bwv-1004_5.ly, drops its \\score block,
and lets LilyPond itself walk the music (so pitches keep their spelling and \\relative is resolved).
Only needed if the source file changes; the extracted events are checked in.
"""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'source', 'bwv-1004_5.ly')
def lilypond_bin():
    p = shutil.which('lilypond')
    if p: return os.path.dirname(p)
    import lilypond            # pip install lilypond
    return os.path.dirname(str(lilypond.executable()))
SCHEME = r"""
#(define (mom->str m) (let ((f (ly:moment-main m))) (format #f "~a/~a" (numerator f) (denominator f))))
#(define (arts m) (map (lambda (a) (let ((n (ly:music-property a 'name)) (d (ly:music-property a 'span-direction)) (t (ly:music-property a 'articulation-type)))
    (format #f "~a~a~a" n (if (number? d) d "") (if (null? t) "" (format #f ":~a" t))))) (ly:music-property m 'articulations)))
#(define (pstr p) (format #f "~a,~a,~a" (ly:pitch-octave p) (ly:pitch-notename p) (ly:pitch-alteration p)))
#(define (walk m t port)
  (let ((name (ly:music-property m 'name)) (e (ly:music-property m 'element)) (es (ly:music-property m 'elements)))
   (cond
    ((eq? name 'NoteEvent) (format port "N ~a ~a ~a ~a\n" (mom->str t) (mom->str (ly:music-length m)) (pstr (ly:music-property m 'pitch)) (arts m)))
    ((eq? name 'RestEvent) (format port "R ~a ~a\n" (mom->str t) (mom->str (ly:music-length m))))
    ((eq? name 'SkipEvent) (format port "S ~a ~a\n" (mom->str t) (mom->str (ly:music-length m))))
    ((eq? name 'EventChord)
       (let ((notes (filter (lambda (x) (eq? (ly:music-property x 'name) 'NoteEvent)) es))
             (others (filter (lambda (x) (not (memq (ly:music-property x 'name) '(NoteEvent)))) es)))
        (format port "C ~a ~a ~a ~a\n" (mom->str t) (mom->str (ly:music-length m)) (map (lambda (n) (pstr (ly:music-property n 'pitch))) notes)
           (map (lambda (a) (format #f "~a~a" (ly:music-property a 'name) (let ((d (ly:music-property a 'span-direction))) (if (number? d) d "")))) others))))
    ((eq? name 'SimultaneousMusic) (for-each (lambda (x) (walk x t port)) es))
    ((pair? es) (let loop ((l es) (tt t)) (if (pair? l) (begin (walk (car l) tt port) (loop (cdr l) (ly:moment-add tt (ly:music-length (car l))))))))
    ((ly:music? e) (walk e t port))
    (else (format port "X ~a ~a\n" (mom->str t) name)))))
#(define (dump name m) (let ((port (open-output-file (string-append "@EVENTS@/" name ".ev")))) (walk m (ly:make-moment 0) port) (close-port port)))
#(dump "v1" melodyOne)
#(dump "v2" melodyTwo)
#(dump "v3" melodyThree)
#(dump "v4" melodyFour)
"""
def main():
    bindir = lilypond_bin()
    tmp = tempfile.mkdtemp()
    work = os.path.join(tmp, 'src.ly'); shutil.copy(SRC, work)
    subprocess.run([os.path.join(bindir, 'convert-ly'), '-e', work], check=True, capture_output=True)
    text = open(work, encoding='utf-8').read()
    head = text[:text.index('\\score {')]
    dump = os.path.join(HERE, '_dump.ly')
    open(dump, 'w', encoding='utf-8').write(head + SCHEME.replace('@EVENTS@', os.path.join(HERE, 'events').replace(os.sep, '/')))
    os.makedirs(os.path.join(HERE, 'events'), exist_ok=True)
    try:
        subprocess.run([os.path.join(bindir, 'lilypond'), '-o', os.path.join(tmp, 'x'), dump], check=True, cwd=HERE)
    finally:
        os.remove(dump)
if __name__ == '__main__':
    main()
