LINE = (
    "At midnight I perform bare-handed surgery on the rotisserie chicken, "
    "then arrange the remains so tomorrow's me blames burglars who broke "
    "in only for the dark meat."
)


def write(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


try:
    write("/output/entry.txt")
except OSError:
    write("entry.txt")
