def main() -> None:
    a_list: list[str | None] = []
    a_list.append("hello")


def hello(y: dict[str | None, int]) -> None:
    z: tuple[str, str | None, str] = ("a", None, "b")
    del z, y
