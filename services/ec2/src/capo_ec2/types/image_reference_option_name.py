"""Generated from Smithy shape ``com.amazonaws.ec2#ImageReferenceOptionName``."""

from typing import Literal, TypeAlias

ImageReferenceOptionName: TypeAlias = Literal[
    "state-name",
    "version-depth",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ImageReferenceOptionName) -> str:
    return value


def _serialize_ec2_query(
    value: ImageReferenceOptionName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
