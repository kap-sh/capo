"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeServiceDeploymentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string_list


class DescribeServiceDeploymentsRequest(TypedDict, closed=True):
    service_deployment_arns: "capo_ecs.types.string_list.StringList"
    """<p>The ARN of the service deployment.</p> <p>You can specify a maximum of 20 ARNs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeServiceDeploymentsRequest) -> dict:
    out: dict = {}
    import capo_ecs.types.string_list

    out["serviceDeploymentArns"] = capo_ecs.types.string_list._serialize_aws_json_1_1(
        value["service_deployment_arns"]
    )
    return out
