"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceCurrentRevisionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_current_revision_summary

ServiceCurrentRevisionSummaryList: TypeAlias = list[
    "capo_ecs.types.service_current_revision_summary.ServiceCurrentRevisionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceCurrentRevisionSummaryList:
    import capo_ecs.types.service_current_revision_summary

    out: ServiceCurrentRevisionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.service_current_revision_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
