"""Generated from Smithy shape ``com.amazonaws.ec2#ResetImageAttributeName``."""

from typing import Literal, TypeAlias

ResetImageAttributeName: TypeAlias = Literal["launchPermission",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ResetImageAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: ResetImageAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
