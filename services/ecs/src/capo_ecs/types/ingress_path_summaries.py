"""Generated from Smithy shape ``com.amazonaws.ecs#IngressPathSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.ingress_path_summary

IngressPathSummaries: TypeAlias = list[
    "capo_ecs.types.ingress_path_summary.IngressPathSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IngressPathSummaries:
    import capo_ecs.types.ingress_path_summary

    out: IngressPathSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.ingress_path_summary._deserialize_aws_json_1_1(item))
    return out
