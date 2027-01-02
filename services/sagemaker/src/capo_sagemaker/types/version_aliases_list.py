"""Generated from Smithy shape ``com.amazonaws.sagemaker#VersionAliasesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.image_version_alias_pattern

VersionAliasesList: TypeAlias = list[
    "capo_sagemaker.types.image_version_alias_pattern.ImageVersionAliasPattern"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VersionAliasesList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> VersionAliasesList:
    return [item for item in data if item is not None]
