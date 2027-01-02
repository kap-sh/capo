"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.parameter_metadata

ParameterMetadataList: TypeAlias = list[
    "capo_ssm.types.parameter_metadata.ParameterMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParameterMetadataList:
    import capo_ssm.types.parameter_metadata

    out: ParameterMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.parameter_metadata._deserialize_aws_json_1_1(item))
    return out
