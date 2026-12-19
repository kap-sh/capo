"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentWaitInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_id
    import capo_codedeploy.types.deployment_wait_reason


class DeploymentWaitInfo(TypedDict, closed=True):
    reason: "capo_codedeploy.types.deployment_wait_reason.DeploymentWaitReason"
    """<p>Why the deployment is waiting. The valid value is:</p> <ul> <li> <p> <code>TARGET_BUSY</code>: Another deployment is running in the deployment group, or the group is reserved for a rollback. The deployment starts when the group is free. Rollbacks start before deployments that you create.</p> </li> </ul> <p>A waiting deployment fails with error code <code>TIMEOUT</code> if it waits longer than the maximum wait time, measured from when it was created. The default is 48 hours. Your account can have a different limit, from 1 hour to 7 days. Rollbacks can wait up to 7 days.</p>"""
    waiting_behind_deployment_id: NotRequired[
        "capo_codedeploy.types.deployment_id.DeploymentId"
    ]
    """<p>The ID of the deployment that this deployment is waiting behind. It can be a deployment that CodeDeploy created in your account, such as a rollback or an update of outdated instances. Deployments that Amazon EC2 Auto Scaling starts never block a waiting deployment, so they never appear here. Absent when no deployment is running in the deployment group.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeploymentWaitInfo) -> dict:
    out: dict = {}
    import capo_codedeploy.types.deployment_wait_reason

    out["reason"] = capo_codedeploy.types.deployment_wait_reason.serialize_aws_json_1_1(
        value["reason"]
    )
    if "waiting_behind_deployment_id" in value:
        out["waitingBehindDeploymentId"] = value["waiting_behind_deployment_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeploymentWaitInfo:
    out: DeploymentWaitInfo = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        import capo_codedeploy.types.deployment_wait_reason

        out["reason"] = (
            capo_codedeploy.types.deployment_wait_reason.deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_codedeploy.types.deployment_wait_reason.DeploymentWaitReason", ""
        )
    if data.get("waitingBehindDeploymentId") is not None:
        out["waiting_behind_deployment_id"] = data["waitingBehindDeploymentId"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeploymentWaitInfo) -> dict:
    out: dict = {}
    import capo_codedeploy.types.deployment_wait_reason

    out["reason"] = capo_codedeploy.types.deployment_wait_reason.serialize_cbor(
        value["reason"]
    )
    if "waiting_behind_deployment_id" in value:
        out["waitingBehindDeploymentId"] = value["waiting_behind_deployment_id"]
    return out


def deserialize_cbor(data: dict) -> DeploymentWaitInfo:
    out: DeploymentWaitInfo = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        import capo_codedeploy.types.deployment_wait_reason

        out["reason"] = capo_codedeploy.types.deployment_wait_reason.deserialize_cbor(
            data["reason"]
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_codedeploy.types.deployment_wait_reason.DeploymentWaitReason", ""
        )
    if data.get("waitingBehindDeploymentId") is not None:
        out["waiting_behind_deployment_id"] = data["waitingBehindDeploymentId"]
    return out
