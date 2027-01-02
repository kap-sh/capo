"""Generated from Smithy shape ``com.amazonaws.ssm#SessionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.session_filter

SessionFilterList: TypeAlias = list["capo_ssm.types.session_filter.SessionFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SessionFilterList) -> list:
    import capo_ssm.types.session_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.session_filter._serialize_aws_json_1_1(item))
    return out
