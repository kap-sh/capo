"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaImageAttributeName``."""

from typing import Literal, TypeAlias

FpgaImageAttributeName: TypeAlias = Literal[
    "description",
    "name",
    "loadPermission",
    "productCodes",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FpgaImageAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: FpgaImageAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
