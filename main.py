"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
Standard library only; no network, no input files, no secrets.
"""

import os

JOKE = "The Wi-Fi password is taped to the router, so the only hacker who can't get in is the one who can't read my handwriting."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
    print("entry written")
