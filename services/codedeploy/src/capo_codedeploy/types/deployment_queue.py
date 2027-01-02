"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentQueue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_queue_status


class DeploymentQueue(TypedDict, closed=True):
    status: NotRequired[
        "capo_codedeploy.types.deployment_queue_status.DeploymentQueueStatus"
    ]
    """<p>Indicates whether deployment queuing is turned on for the deployment group. If this option is set to <code>ENABLED</code>, a deployment created while another deployment is in progress waits with status <code>Queued</code> and starts when the deployment group is free. Only one such deployment can wait at a time. If this option is set to <code>DISABLED</code> or is unspecified, a deployment created while another deployment is in progress fails with <code>DeploymentLimitExceededException</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentQueue) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_codedeploy.types.deployment_queue_status

        out["status"] = (
            capo_codedeploy.types.deployment_queue_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DeploymentQueue:
    out: DeploymentQueue = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codedeploy.types.deployment_queue_status

        out["status"] = (
            capo_codedeploy.types.deployment_queue_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeploymentQueue) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_codedeploy.types.deployment_queue_status

        out["status"] = capo_codedeploy.types.deployment_queue_status._serialize_cbor(
            value["status"]
        )
    return out


def _deserialize_cbor(data: dict) -> DeploymentQueue:
    out: DeploymentQueue = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codedeploy.types.deployment_queue_status

        out["status"] = capo_codedeploy.types.deployment_queue_status._deserialize_cbor(
            data["status"]
        )
    return out
