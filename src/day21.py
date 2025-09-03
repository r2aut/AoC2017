"""Day 21: Fractal Art"""

import re
from collections import Counter
from math import sqrt
from typing import Dict, Iterable, List, Optional, Sequence
from rich.progress import Progress


class Image:
    INIT_STR = ".#./..#/###"

    def __init__(self, picture=INIT_STR) -> None:
        self.rows: List[str] = picture.split("/")

    def __str__(self) -> str:
        return "\n".join(self.rows)

    def __repr__(self) -> str:
        return "/".join(self.rows)

    def key(self) -> str:
        return "/".join(self.rows)

    def __bool__(self) -> bool:
        return all((len(row) == len(self.rows) for row in self.rows))

    def __len__(self) -> int:
        assert bool(self)
        return len(self.rows)

    def __eq__(self, value: object) -> bool:
        return isinstance(value, Image) and self.rows == value.rows

    def __getitem__(self, idx: int) -> str:
        return self.rows[idx]

    def rotate(self) -> None:
        """Rotate the image left on place"""
        new_rows = []
        for ch_pos in range(len(self)):
            line_list = []
            for row_pos in range(len(self)):
                line_list.append(self.rows[row_pos][len(self) - ch_pos - 1])
            line = "".join(line_list)
            new_rows.append(line)
        self.rows = new_rows

    def flip_vert(self) -> None:
        """Flip image verticaly on place"""
        self.rows = list(reversed(self.rows))

    def split(self) -> tuple:
        """Split big image on small tiles"""
        result = []

        # split on 2x2 tiles (rule 1)
        if len(self) > 2 and len(self) % 2 == 0:
            for pair_num in range(len(self) // 2):
                row0 = self.rows[pair_num * 2]  # odd row
                row1 = self.rows[pair_num * 2 + 1]  # even row
                for ch_num in range(len(self) // 2):
                    ch_grp0 = row0[ch_num * 2 : ch_num * 2 + 2 :]
                    ch_grp1 = row1[ch_num * 2 : ch_num * 2 + 2 :]
                    result.append(Image(ch_grp0 + "/" + ch_grp1))

        # split in 3x3 tiles (rule2)
        elif len(self) > 3 and len(self) % 3 == 0:
            for three_num in range(len(self) // 3):
                row0 = self.rows[three_num * 3]
                row1 = self.rows[three_num * 3 + 1]
                row2 = self.rows[three_num * 3 + 2]
                for ch_num in range(len(self) // 3):
                    ch_grp0 = row0[ch_num * 3 : ch_num * 3 + 3 :]
                    ch_grp1 = row1[ch_num * 3 : ch_num * 3 + 3 :]
                    ch_grp2 = row2[ch_num * 3 : ch_num * 3 + 3 :]
                    result.append(Image(ch_grp0 + "/" + ch_grp1 + "/" + ch_grp2))

        else:
            result.append(self)
        return tuple(result)

    def number_on_pixels(self) -> int:
        c = Counter("".join(self.rows))
        return c.get("#", 0)

    @classmethod
    def unify_images(cls, images: Sequence) -> "Image":
        """Construct image from the seria of small tales"""

        col_num = int(sqrt(len(images)))  # the number of images should be the full x^2
        assert col_num * col_num == len(images)  # check the "fullness" if quadrat

        res_str = ""

        for c in range(col_num):  # on tales in one column
            for i in range(len(images[0 * col_num])):  # on rows in one tale
                for j in range(col_num):  # on tales in one row
                    res_str += images[c * col_num + j][i]
                res_str += "/"
        res_str = res_str[0:-1]  # remove last '/'

        return Image(res_str)

    def enhance(
        self,
        rules: Dict[str, str],
        times=1,
        /,
        progress: Optional[Progress] = None,
        prog_text: str = "Working...",
    ) -> None:
        """Enhance image according to enhancement rules"""
        if progress:
            task_id = progress.add_task(prog_text, total=times)

        for _ in range(times):

            ims = self.split()
            if len(ims) > 1:
                new_ims = []
                for image in ims:
                    image.enhance(rules)
                    new_ims.append(image)
                self.rows = Image.unify_images(tuple(new_ims)).rows
            else:
                new_image_str = rules[self.key()]
                new_rows = new_image_str.split("/")
                self.rows = new_rows

            if progress:
                progress.update(task_id, advance=1)


def read_data(lines: Iterable) -> Dict[str, str]:
    """Read data from iterable source"""
    template_str = r"([.#/]*) => ([.#/]*)"
    template = re.compile(template_str)
    result: Dict[str, str] = {}
    for line in lines:
        m = template.search(line)
        if m:
            result[m.group(1)] = m.group(2)

    return result


def prepare_data(data: Dict[str, str]) -> Dict[str, str]:
    """Prepare data for all possible flips and rotations"""
    result: Dict[str, str] = {}
    for k, v in data.items():
        key_str = k
        for _ in range(4):
            result[key_str] = v
            new_image = Image(key_str)
            new_image.rotate()
            key_str = new_image.key()

        new_image.flip_vert()
        key_str = new_image.key()
        for _ in range(4):
            result[key_str] = v
            new_image = Image(key_str)
            new_image.rotate()
            key_str = new_image.key()

    return result


def main():
    image = Image()

    with open("puzzles/day21.txt", encoding="utf-8") as file:
        enh_rules = read_data(file)
    enh_rules = prepare_data(enh_rules)

    image = Image()

    progress = Progress()
    progress.start()

    times_1 = 5
    image.enhance(enh_rules, times_1, progress=progress, prog_text="Part 1 ...")
    res_1 = image.number_on_pixels()

    times_2 = 18
    image.enhance(enh_rules, times_2 - times_1, progress=progress, prog_text="Part 2 ...")
    res_2 = image.number_on_pixels()
    progress.stop()
    print(f"(Part 1) {res_1} pixels stay on after {times_1} iterations")
    print(f"(Part 2) {res_2} pixels stay on after {times_2} iterations")


if __name__ == "__main__":
    main()
