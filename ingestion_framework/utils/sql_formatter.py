class SqlFormatter:

    INDENT = "    "

    # --------------------------------------------------

    @classmethod
    def comma_list(
        cls,
        items,
        indent=1,
    ):

        prefix = cls.INDENT * indent

        return ",\n".join(f"{prefix}{item}" for item in items)

    # --------------------------------------------------

    @classmethod
    def and_list(
        cls,
        items,
        indent=1,
    ):

        prefix = cls.INDENT * indent

        return ("\n" + prefix + "AND ").join(items)

    # --------------------------------------------------

    @classmethod
    def newline_list(
        cls,
        items,
        indent=1,
    ):

        prefix = cls.INDENT * indent

        return "\n".join(f"{prefix}{item}" for item in items)

    # --------------------------------------------------

    @classmethod
    def parenthesized(
        cls,
        text,
    ):

        return f"(\n{text}\n)"
