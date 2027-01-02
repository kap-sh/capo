"""Generated from Smithy shape ``com.amazonaws.cleanrooms#MemberAbility``."""

from typing import Literal, TypeAlias, cast

MemberAbility: TypeAlias = Literal[
    "CAN_QUERY",
    "CAN_RECEIVE_RESULTS",
    "CAN_RUN_JOB",
    "CAN_EXPORT_QUERY_ANALYSIS_LOG",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemberAbility) -> str:
    return value


def _deserialize_json(data: str) -> MemberAbility:
    return cast(MemberAbility, data)
