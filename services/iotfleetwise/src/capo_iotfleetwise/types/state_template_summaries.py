"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#StateTemplateSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.state_template_summary

StateTemplateSummaries: TypeAlias = list[
    "capo_iotfleetwise.types.state_template_summary.StateTemplateSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StateTemplateSummaries:
    import capo_iotfleetwise.types.state_template_summary

    out: StateTemplateSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.state_template_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
