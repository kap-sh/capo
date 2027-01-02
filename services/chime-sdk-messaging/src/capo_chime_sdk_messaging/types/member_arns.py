"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#MemberArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn

MemberArns: TypeAlias = list["capo_chime_sdk_messaging.types.chime_arn.ChimeArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: MemberArns) -> list:
    return list(value)
