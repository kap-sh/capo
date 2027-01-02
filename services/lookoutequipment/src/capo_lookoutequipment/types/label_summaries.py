"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#LabelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.label_summary

LabelSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.label_summary.LabelSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LabelSummaries:
    import capo_lookoutequipment.types.label_summary

    out: LabelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.label_summary._deserialize_aws_json_1_0(item)
        )
    return out
