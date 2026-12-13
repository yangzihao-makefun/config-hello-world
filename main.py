import os

# Modern Hello World: stakeholders first, greeting second.
# The YAML priest blesses the indentation.
# Revised: auth, telemetry, flags — the greeting comes last.
LINE = 'It needed 400 lines because Hello World now has stakeholders: auth, telemetry, feature flags, and a YAML priest to bless the indentation.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
