import os

LINE = (
    "Recalculating: in 400 metres, turn left onto the road you missed "
    "12 minutes ago, then continue straight; the lake you are in is not a shortcut."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
