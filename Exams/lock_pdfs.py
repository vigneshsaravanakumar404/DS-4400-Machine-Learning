"""Encrypt every PDF in Exams/*/private/ into a password-locked copy next to it.

    python Exams/lock_pdfs.py            # lock
    python Exams/lock_pdfs.py --check    # test a password against the locked copies

Prompts for the password (hidden, typed twice) and writes
Exams/<Exam>/<name>.locked.pdf with AES-256. Only the locked copies are
committed; private/ is gitignored.
"""
import getpass
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter

EXAMS = Path(__file__).resolve().parent


def check():
    """Try a password against every locked PDF without writing anything."""
    locked = sorted(EXAMS.glob("*/*.locked.pdf"))
    if not locked:
        sys.exit("No *.locked.pdf files found.")
    password = getpass.getpass("Password to test (hidden): ")
    ok = True
    for path in locked:
        reader = PdfReader(path)
        unlocked = reader.decrypt(password) != 0
        ok = ok and unlocked
        detail = f"{len(reader.pages)} pages" if unlocked else "wrong password"
        print(f"  {'UNLOCKED' if unlocked else 'FAILED  '}  {path.relative_to(EXAMS)} ({detail})")
    print("\nAll files unlock." if ok else "\nSome files did not unlock.")


def main():
    if "--check" in sys.argv:
        return check()
    sources = sorted(EXAMS.glob("*/private/*.pdf"))
    if not sources:
        sys.exit("No PDFs found in Exams/*/private/")

    print("Files to lock:")
    for src in sources:
        print("  " + str(src.relative_to(EXAMS)))

    password = getpass.getpass("\nPassword (hidden): ")
    if not password:
        sys.exit("Empty password, nothing written.")
    if getpass.getpass("Confirm password:  ") != password:
        sys.exit("Passwords did not match, nothing written.")

    for src in sources:
        out = src.parent.parent / f"{src.stem}.locked.pdf"
        writer = PdfWriter(clone_from=PdfReader(src))
        writer.encrypt(user_password=password, owner_password=password, algorithm="AES-256")
        with open(out, "wb") as f:
            writer.write(f)
        print("  wrote " + str(out.relative_to(EXAMS)))

    print("\nDone. You can close this window.")


if __name__ == "__main__":
    main()
