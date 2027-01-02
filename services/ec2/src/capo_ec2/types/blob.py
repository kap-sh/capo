"""Generated from Smithy shape ``com.amazonaws.ec2#Blob``."""

import base64
from typing import TypeAlias

Blob: TypeAlias = bytes


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: Blob) -> str:
    return base64.b64encode(value).decode("ascii")


def _serialize_ec2_query(
    value: Blob, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
