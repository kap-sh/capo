"""Generated from Smithy shape ``com.amazonaws.ses#RawMessageData``."""

import base64
from typing import TypeAlias

RawMessageData: TypeAlias = bytes


# --- awsQuery ser/de ---
def to_query_text(value: RawMessageData) -> str:
    return base64.b64encode(value).decode("ascii")


def serialize_query(
    value: RawMessageData, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
