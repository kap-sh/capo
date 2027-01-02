"""Generated from Smithy shape ``com.amazonaws.sagemaker#AdditionalCodeRepositoryNamesOrUrls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.code_repository_name_or_url

AdditionalCodeRepositoryNamesOrUrls: TypeAlias = list[
    "capo_sagemaker.types.code_repository_name_or_url.CodeRepositoryNameOrUrl"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdditionalCodeRepositoryNamesOrUrls) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AdditionalCodeRepositoryNamesOrUrls:
    return [item for item in data if item is not None]
