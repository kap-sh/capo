"""Generated from Smithy shape ``com.amazonaws.apprunner#ServiceArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn

ServiceArnList: TypeAlias = list[
    "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ServiceArnList:
    return [item for item in data if item is not None]
