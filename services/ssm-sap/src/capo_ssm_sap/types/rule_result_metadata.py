"""Generated from Smithy shape ``com.amazonaws.ssmsap#RuleResultMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.rule_result_metadata_key
    import capo_ssm_sap.types.rule_result_metadata_value

RuleResultMetadata: TypeAlias = dict[
    "capo_ssm_sap.types.rule_result_metadata_key.RuleResultMetadataKey",
    "capo_ssm_sap.types.rule_result_metadata_value.RuleResultMetadataValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleResultMetadata:
    out: RuleResultMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
