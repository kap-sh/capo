"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.cloud_formation_target
    import capo_codedeploy.types.deployment_target_type
    import capo_codedeploy.types.ecs_target
    import capo_codedeploy.types.instance_target
    import capo_codedeploy.types.lambda_target


class DeploymentTarget(TypedDict, closed=True):
    deployment_target_type: NotRequired[
        "capo_codedeploy.types.deployment_target_type.DeploymentTargetType"
    ]
    """<p>The deployment type that is specific to the deployment's compute platform or deployments initiated by a CloudFormation stack update.</p>"""
    instance_target: NotRequired["capo_codedeploy.types.instance_target.InstanceTarget"]
    """<p> Information about the target for a deployment that uses the EC2/On-premises compute platform. </p>"""
    lambda_target: NotRequired["capo_codedeploy.types.lambda_target.LambdaTarget"]
    """<p> Information about the target for a deployment that uses the Lambda compute platform. </p>"""
    ecs_target: NotRequired["capo_codedeploy.types.ecs_target.ECSTarget"]
    """<p> Information about the target for a deployment that uses the Amazon ECS compute platform. </p>"""
    cloud_formation_target: NotRequired[
        "capo_codedeploy.types.cloud_formation_target.CloudFormationTarget"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploymentTarget:
    out: DeploymentTarget = {}  # type: ignore[typeddict-item]
    if data.get("deploymentTargetType") is not None:
        import capo_codedeploy.types.deployment_target_type

        out["deployment_target_type"] = (
            capo_codedeploy.types.deployment_target_type._deserialize_aws_json_1_1(
                data["deploymentTargetType"]
            )
        )
    if data.get("instanceTarget") is not None:
        import capo_codedeploy.types.instance_target

        out["instance_target"] = (
            capo_codedeploy.types.instance_target._deserialize_aws_json_1_1(
                data["instanceTarget"]
            )
        )
    if data.get("lambdaTarget") is not None:
        import capo_codedeploy.types.lambda_target

        out["lambda_target"] = (
            capo_codedeploy.types.lambda_target._deserialize_aws_json_1_1(
                data["lambdaTarget"]
            )
        )
    if data.get("ecsTarget") is not None:
        import capo_codedeploy.types.ecs_target

        out["ecs_target"] = capo_codedeploy.types.ecs_target._deserialize_aws_json_1_1(
            data["ecsTarget"]
        )
    if data.get("cloudFormationTarget") is not None:
        import capo_codedeploy.types.cloud_formation_target

        out["cloud_formation_target"] = (
            capo_codedeploy.types.cloud_formation_target._deserialize_aws_json_1_1(
                data["cloudFormationTarget"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeploymentTarget:
    out: DeploymentTarget = {}  # type: ignore[typeddict-item]
    if data.get("deploymentTargetType") is not None:
        import capo_codedeploy.types.deployment_target_type

        out["deployment_target_type"] = (
            capo_codedeploy.types.deployment_target_type._deserialize_cbor(
                data["deploymentTargetType"]
            )
        )
    if data.get("instanceTarget") is not None:
        import capo_codedeploy.types.instance_target

        out["instance_target"] = (
            capo_codedeploy.types.instance_target._deserialize_cbor(
                data["instanceTarget"]
            )
        )
    if data.get("lambdaTarget") is not None:
        import capo_codedeploy.types.lambda_target

        out["lambda_target"] = capo_codedeploy.types.lambda_target._deserialize_cbor(
            data["lambdaTarget"]
        )
    if data.get("ecsTarget") is not None:
        import capo_codedeploy.types.ecs_target

        out["ecs_target"] = capo_codedeploy.types.ecs_target._deserialize_cbor(
            data["ecsTarget"]
        )
    if data.get("cloudFormationTarget") is not None:
        import capo_codedeploy.types.cloud_formation_target

        out["cloud_formation_target"] = (
            capo_codedeploy.types.cloud_formation_target._deserialize_cbor(
                data["cloudFormationTarget"]
            )
        )
    return out
