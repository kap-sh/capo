"""Generated from Smithy shape ``com.amazonaws.ecr#RepositoryScanningConfigurationFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.repository_scanning_configuration_failure

RepositoryScanningConfigurationFailureList: TypeAlias = list[
    "capo_ecr.types.repository_scanning_configuration_failure.RepositoryScanningConfigurationFailure"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryScanningConfigurationFailureList:
    import capo_ecr.types.repository_scanning_configuration_failure

    out: RepositoryScanningConfigurationFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.repository_scanning_configuration_failure._deserialize_aws_json_1_1(
                item
            )
        )
    return out
