import os

# Config-file excuse entry: 400 lines before anyone says hello.
# Every stakeholder gets a section, every flag gets a default,
# and somewhere near the end the greeting finally appears.
# Revision: stakeholders, telemetry, flags, then hello.
# The config is the product now; the greeting is a feature.
# Somewhere in those 400 lines, hello is still in there.
LINE = (
    "It needed 400 lines because Hello World now has stakeholders: "
    "auth, telemetry, feature flags, and a YAML priest to bless "
    "the indentation."
)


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
