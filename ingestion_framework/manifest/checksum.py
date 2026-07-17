import hashlib


class Checksum:

    @staticmethod
    def generate(
        sql: str,
    ) -> str:

        return hashlib.sha256(sql.encode()).hexdigest()
