"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#LabelGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_group_summary

LabelGroupSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.label_group_summary.LabelGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LabelGroupSummaries:
    import capo_lookoutequipment.types.label_group_summary

    out: LabelGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.label_group_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
