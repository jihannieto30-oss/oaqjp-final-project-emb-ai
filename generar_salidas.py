"""Run tasks 2b, 3b, 4b and 5b against Watson NLP and save the real output.

Run it inside the Skills Network lab: python3 generar_salidas.py
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
ANSWERS = ROOT / "respuestas"

# Interactive Python console that reads its lines from argv and echoes them.
CONSOLE = """
import code, sys
sys.path.insert(0, "")
lines = iter(sys.argv[1:])
def read(prompt=""):
    line = next(lines, None)
    if line is None:
        raise EOFError
    print(prompt + line, flush=True)
    return line
code.interact(readfunc=read, exitmsg="")
"""

SESSIONS = [
    ("3", "2b_application_creation", "2a_emotion_detection.py",
     "from emotion_detection import emotion_detector", "I love this new technology."),
    ("5", "3b_formatted_output_test", "3a_output_formatting.py",
     "from emotion_detection import emotion_detector", "I am so happy I am doing this"),
    ("7", "4b_packaging_test", None,
     "from EmotionDetection import emotion_detector", "I hate working long hours"),
]


def run(command, folder):
    """Run a command and return its exit code and its combined output."""
    done = subprocess.run(command, cwd=folder, text=True, check=False,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return done.returncode, done.stdout


def save(question, name, output, passed):
    """Print the output, and save it only if the run passed."""
    print(f"\n===== PREGUNTA {question} ({name}) =====\n{output}")
    if not passed:
        sys.exit("ERROR: fallo esta prueba; no se guardo. Ejecutalo dentro del laboratorio.")
    (ANSWERS / name).write_text(output, encoding="utf-8")


def main():
    """Generate the four terminal outputs."""
    for question, name, source, import_line, text in SESSIONS:
        with tempfile.TemporaryDirectory() as temp:
            folder = ROOT
            if source:
                folder = temp
                shutil.copy(ANSWERS / source, pathlib.Path(temp) / "emotion_detection.py")
            _, output = run([sys.executable, "-c", CONSOLE, import_line,
                             f'emotion_detector("{text}")'], folder)
        passed = "Traceback" not in output and "anger" in output and "sadness" in output
        save(question, name, output, passed)
    status, output = run([sys.executable, "test_emotion_detection.py"], ROOT)
    save("9", "5b_unit_testing_result", output, status == 0)


if __name__ == "__main__":
    main()
