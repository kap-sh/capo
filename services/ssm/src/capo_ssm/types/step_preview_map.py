"""Generated from Smithy shape ``com.amazonaws.ssm#StepPreviewMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.impact_type
    import capo_ssm.types.integer

StepPreviewMap: TypeAlias = dict[
    "capo_ssm.types.impact_type.ImpactType", "capo_ssm.types.integer.Integer"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepPreviewMap:
    out: StepPreviewMap = {}
    for key, value in data.items():
        import capo_ssm.types.impact_type

        if value is None:
            continue
        out[capo_ssm.types.impact_type._deserialize_aws_json_1_1(key)] = value
    return out
