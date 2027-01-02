"""Generated from Smithy shape ``com.amazonaws.ec2#TargetStorageTier``."""

from typing import Literal, TypeAlias

TargetStorageTier: TypeAlias = Literal["archive",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: TargetStorageTier) -> str:
    return value


def _serialize_ec2_query(
    value: TargetStorageTier, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
