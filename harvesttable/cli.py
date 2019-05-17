"""Admin commands."""
import sys

from . import db, reports


def main(argv=None):
    argv = argv or sys.argv[1:]
    conn = db.connect("instance/harvesttable.db")
    if argv and argv[0] == "covers":
        print(reports.covers_by_slot(conn, int(argv[1])))
    else:
        print("usage: python -m harvesttable.cli covers <venue_id>")


if __name__ == "__main__":
    main()
