"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DataSourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.data_source_summary

DataSourceSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.data_source_summary.DataSourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceSummaries:
    import capo_bedrock_agent.types.data_source_summary

    out: DataSourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.data_source_summary._deserialize_json(item))
    return out
