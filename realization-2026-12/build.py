"""python3 build.py                                  regenerate parts.ily, run the checks, engrave score + MIDI into out/
python3 build.py audio /path/to/VSCO-2-CE        also render the mock-up (numpy, scipy, soundfile, ffmpeg)"""
import os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); py = sys.executable
def run(*a): subprocess.run(a, check=True, cwd=HERE)
def lilypond():
    p = shutil.which('lilypond')
    if p: return p
    import lilypond as lp            # pip install lilypond
    return str(lp.executable())
run(py, 'tools/gen.py'); run(py, 'tools/check.py'); run(lilypond(), '-o', 'out/bwv1004a', 'bwv1004a.ly')
if sys.argv[1:2] == ['audio']:
    vsco = os.path.abspath(sys.argv[2])
    run(py, 'tools/samples.py', vsco, 'out/samples.json')
    run(py, 'tools/render_audio.py', vsco, 'out/samples.json', 'out/mix.wav')
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', 'out/mix.wav', '-af', 'loudnorm=I=-19:TP=-1.5:LRA=18', '-ar', '44100', '-b:a', '192k', 'out/BWV1004a_mockup.mp3')
    os.remove(os.path.join(HERE, 'out', 'mix.wav'))
