"""Generated from Smithy shape ``com.amazonaws.emr#StudioSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.studio_summary

StudioSummaryList: TypeAlias = list["capo_emr.types.studio_summary.StudioSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StudioSummaryList:
    import capo_emr.types.studio_summary

    out: StudioSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.studio_summary._deserialize_aws_json_1_1(item))
    return out
