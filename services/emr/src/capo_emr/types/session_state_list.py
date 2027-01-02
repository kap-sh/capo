"""Generated from Smithy shape ``com.amazonaws.emr#SessionStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.session_state

SessionStateList: TypeAlias = list["capo_emr.types.session_state.SessionState"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SessionStateList) -> list:
    import capo_emr.types.session_state

    out: list = []
    for item in value:
        out.append(capo_emr.types.session_state._serialize_aws_json_1_1(item))
    return out
