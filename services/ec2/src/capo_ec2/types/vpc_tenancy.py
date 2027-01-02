"""Generated from Smithy shape ``com.amazonaws.ec2#VpcTenancy``."""

from typing import Literal, TypeAlias

VpcTenancy: TypeAlias = Literal["default",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpcTenancy) -> str:
    return value


def _serialize_ec2_query(
    value: VpcTenancy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
