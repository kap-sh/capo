"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DeploySystemInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iotthingsgraph.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.greengrass_deployment_id
    import capo_iotthingsgraph.types.system_instance_summary


class DeploySystemInstanceResponse(TypedDict, closed=True):
    summary: "capo_iotthingsgraph.types.system_instance_summary.SystemInstanceSummary"
    """<p>An object that contains summary information about a system instance that was deployed. </p>"""
    greengrass_deployment_id: NotRequired[
        "capo_iotthingsgraph.types.greengrass_deployment_id.GreengrassDeploymentId"
    ]
    """<p>The ID of the Greengrass deployment used to deploy the system instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploySystemInstanceResponse:
    out: DeploySystemInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_instance_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_instance_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    else:
        raise DeserializationError("DeploySystemInstanceResponse.summary required")
    if data.get("greengrassDeploymentId") is not None:
        out["greengrass_deployment_id"] = data["greengrassDeploymentId"]
    return out
