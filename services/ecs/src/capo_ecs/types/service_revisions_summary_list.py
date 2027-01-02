"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceRevisionsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_revision_summary

ServiceRevisionsSummaryList: TypeAlias = list[
    "capo_ecs.types.service_revision_summary.ServiceRevisionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceRevisionsSummaryList:
    import capo_ecs.types.service_revision_summary

    out: ServiceRevisionsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.service_revision_summary._deserialize_aws_json_1_1(item)
        )
    return out
