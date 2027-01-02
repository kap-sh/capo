"""Generated from Smithy shape ``com.amazonaws.kendra#ListOfGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.group_summary

ListOfGroupSummaries: TypeAlias = list["capo_kendra.types.group_summary.GroupSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfGroupSummaries:
    import capo_kendra.types.group_summary

    out: ListOfGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.group_summary._deserialize_aws_json_1_1(item))
    return out
