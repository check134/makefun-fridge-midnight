LINE = "I opened the fridge at midnight and ate the cake I'd been saving for a better version of me — apparently he wasn't coming."


def write(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


try:
    write("/output/entry.txt")
except OSError:
    write("entry.txt")
