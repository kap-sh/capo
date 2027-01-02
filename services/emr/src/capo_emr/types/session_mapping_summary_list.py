"""Generated from Smithy shape ``com.amazonaws.emr#SessionMappingSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.session_mapping_summary

SessionMappingSummaryList: TypeAlias = list[
    "capo_emr.types.session_mapping_summary.SessionMappingSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SessionMappingSummaryList:
    import capo_emr.types.session_mapping_summary

    out: SessionMappingSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.session_mapping_summary._deserialize_aws_json_1_1(item)
        )
    return out
