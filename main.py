# Standup alibi: a toaster hostage negotiation ate the whole morning.
import os

# The entry is a single fixed one-liner by design: the bounty scores one
# exact alibi line, so there is no template or variation to generate --
# TEXT is one constant, and main() just writes it verbatim.
TEXT = "My toaster held my tie hostage for breadcrumbs, so I missed standup."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
