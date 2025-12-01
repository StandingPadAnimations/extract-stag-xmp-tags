# Copyright (C) 2025 Maryam Sheikh (Mahid Sheikh)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

from pathlib import Path
import sys
from xml.dom.minidom import parse


def xmp_to_txt(input_file: Path) -> bool:
    document = None
    with open(input_file, "r") as f:
        document = parse(f)

    xp_meta = document.getElementsByTagName("x:xmpmeta")
    if len(xp_meta) != 1:
        print("XMP must only have one x:xmpmeta tag!")
        return False

    xp_meta = xp_meta[0]
    subject = xp_meta.getElementsByTagName("dc:subject")

    if len(subject) != 1:
        print("File has more than one subject!")
        return False

    subject = subject[0]
    bag = subject.getElementsByTagName("rdf:Bag")

    if len(bag) != 1:
        print("Subject has more than one bag!")
        return False

    bag = bag[0]
    li = bag.getElementsByTagName("rdf:li")
    tags = []
    for tag in li:
        for child in tag.childNodes:
            tags.append(child.nodeValue)

    trimmed_tags = tags[1:]  # remove leading st

    with open(input_file.with_suffix(".txt"), "w") as f:
        f.writelines([t + "\n" for t in trimmed_tags])

    return True


def main() -> None:
    if len(sys.argv) < 2:
        print("Must input file to convert!")
        return

    input_file = Path(sys.argv[1])

    if not input_file.exists():
        print("File does not exist!")
        return

    if input_file.is_dir():
        for file in input_file.rglob("*.xmp"):
            res = xmp_to_txt(file)
            if not res:
                return
    else:
        if input_file.suffix != ".xmp":
            print("Input must be .xmp file!")
            return
        res = xmp_to_txt(input_file)
        if not res:
            return


if __name__ == "__main__":
    main()
