"""Generated from Smithy shape ``com.amazonaws.ssm#OpsMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_metadata

OpsMetadataList: TypeAlias = list["capo_ssm.types.ops_metadata.OpsMetadata"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OpsMetadataList:
    import capo_ssm.types.ops_metadata

    out: OpsMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.ops_metadata._deserialize_aws_json_1_1(item))
    return out
