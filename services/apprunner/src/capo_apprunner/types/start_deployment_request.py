"""Generated from Smithy shape ``com.amazonaws.apprunner#StartDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn


class StartDeploymentRequest(TypedDict, closed=True):
    service_arn: "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    """<p>The Amazon Resource Name (ARN) of the App Runner service that you want to manually deploy to.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartDeploymentRequest) -> dict:
    out: dict = {}
    out["ServiceArn"] = value["service_arn"]
    return out
