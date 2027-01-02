"""Generated from Smithy shape ``com.amazonaws.ses#RawMessageData``."""

import base64
from typing import TypeAlias

RawMessageData: TypeAlias = bytes


# --- awsQuery ser/de ---
def _to_query_text(value: RawMessageData) -> str:
    return base64.b64encode(value).decode("ascii")


def _serialize_query(
    value: RawMessageData, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
