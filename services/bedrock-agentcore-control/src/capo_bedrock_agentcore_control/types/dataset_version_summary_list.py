"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DatasetVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.dataset_version_summary

DatasetVersionSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.dataset_version_summary.DatasetVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetVersionSummaryList:
    import capo_bedrock_agentcore_control.types.dataset_version_summary

    out: DatasetVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.dataset_version_summary._deserialize_json(
                item
            )
        )
    return out
