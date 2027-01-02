"""Generated from Smithy shape ``com.amazonaws.ec2#ResetImageAttributeName``."""

from typing import Literal, TypeAlias

ResetImageAttributeName: TypeAlias = Literal["launchPermission",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ResetImageAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: ResetImageAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
