"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_summary

CollectionGroupSummaries: TypeAlias = list[
    "capo_opensearchserverless.types.collection_group_summary.CollectionGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CollectionGroupSummaries:
    import capo_opensearchserverless.types.collection_group_summary

    out: CollectionGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.collection_group_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
