"""Generated from Smithy shape ``com.amazonaws.bedrock#ProvisionedModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.provisioned_model_summary

ProvisionedModelSummaries: TypeAlias = list[
    "capo_bedrock.types.provisioned_model_summary.ProvisionedModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProvisionedModelSummaries:
    import capo_bedrock.types.provisioned_model_summary

    out: ProvisionedModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.provisioned_model_summary._deserialize_json(item))
    return out
