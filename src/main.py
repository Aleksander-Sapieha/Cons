import sys
import base64
import pathlib

contributors = []

def get_prefix(file):
    ext = pathlib.Path(file).suffix.lower()

    if ext in [".py", ".lua", ".pym", ".py0", ".ogpy"]:
        return "#baseofa:"
    elif ext in [".asm", ".s", ".lnasm64", ".lnasm32", ".wnasm64", ".wnasm32"]:
        return ";baseofa:"
    elif ext in [".c", ".cpp", ".hc", ".h",
                 ".hpp", ".hh", ".m", ".mpp", 
                 ".mm", ".cs", ".kt", ".js",
                 ".java", ".ts", ".css"]:
        return "//baseofa:"

    elif ext in [".html", ".xml", ".htm", ".xhtml"]:
        return "<!--baseofa"

    return None


def read_contributors(file, prefix):
    global contributors

    file.seek(0)

    for line in file:
        if line.startswith(prefix):
            try:
                encoded = line.split(":", 1)[1].strip()
                decoded = base64.b64decode(encoded).decode("utf-8")

                for contributor in decoded.split("|"):
                    if contributor and contributor not in contributors:
                        contributors.append(contributor)
            except Exception:
                print("Invalid contributors data")

            break


def write_contributors(file, prefix):
    global contributors

    file.seek(0)
    lines = file.readlines()

    encoded = base64.b64encode(
        "|".join(contributors).encode("utf-8")
    ).decode("ascii")

    for i, line in enumerate(lines):
        if line.startswith(prefix):
            lines[i] = "\n" + prefix + encoded + "\n"
            break
    else:
        lines.append("\n" + prefix + encoded + "\n")

    file.seek(0)
    file.writelines(lines)
    file.truncate()


def main():
    if len(sys.argv) < 3:
        print("Usage: cons [display|update] <file>")
        return

    command = sys.argv[1]
    filename = sys.argv[2]

    prefix = get_prefix(filename)

    if prefix is None:
        print("Unsupported file extension")
        return

    if command == "display":
        with open(filename, "r+") as file:
            read_contributors(file, prefix)

            for contributor in contributors:
                print(contributor)

            if not contributors:
                print("No contributors found")

    elif command == "update":
        with open(filename, "r+") as file:
            read_contributors(file, prefix)

            print("Enter your name:")
            name = input("> ").strip()

            if not name:
                print("Name cannot be empty")
                return

            if name in contributors:
                print("Your name is already added")
                return

            contributors.append(name)
            write_contributors(file, prefix)

            print("Contributor added!")

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()

# Don't touch anything below:

#baseofa:QWxla3NhbmRlciBTYXBpZWhh
