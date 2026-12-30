"""Generated from Smithy shape ``com.amazonaws.sns#Binary``."""

import base64
from typing import TypeAlias

Binary: TypeAlias = bytes


# --- awsQuery ser/de ---
def to_query_text(value: Binary) -> str:
    return base64.b64encode(value).decode("ascii")


def serialize_query(value: Binary, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, to_query_text(value)))
