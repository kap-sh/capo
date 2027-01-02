"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_association

ResourceAssociations: TypeAlias = list[
    "capo_sagemaker.types.resource_association.ResourceAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceAssociations:
    import capo_sagemaker.types.resource_association

    out: ResourceAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.resource_association._deserialize_aws_json_1_1(item)
        )
    return out
