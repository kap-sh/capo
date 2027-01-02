"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationResourceData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.investigation_ec2_instance
    import capo_guardduty.types.investigation_ecs_cluster
    import capo_guardduty.types.investigation_eks_cluster
    import capo_guardduty.types.lambda_function
    import capo_guardduty.types.rds_db_instance
    import capo_guardduty.types.rds_db_user


class InvestigationResourceData(TypedDict, closed=True):
    ec2_instance: NotRequired[
        "capo_guardduty.types.investigation_ec2_instance.InvestigationEc2Instance"
    ]
    """<p>Details about an Amazon EC2 instance.</p>"""
    lambda_function: NotRequired["capo_guardduty.types.lambda_function.LambdaFunction"]
    """<p>Details about an Lambda function.</p>"""
    rds_db_instance: NotRequired["capo_guardduty.types.rds_db_instance.RdsDbInstance"]
    """<p>Details about an Amazon RDS database instance.</p>"""
    rds_db_user: NotRequired["capo_guardduty.types.rds_db_user.RdsDbUser"]
    """<p>Details about the user that logged in to an Amazon RDS database instance.</p>"""
    eks_cluster: NotRequired[
        "capo_guardduty.types.investigation_eks_cluster.InvestigationEksCluster"
    ]
    """<p>Details about an Amazon EKS cluster.</p>"""
    ecs_cluster: NotRequired[
        "capo_guardduty.types.investigation_ecs_cluster.InvestigationEcsCluster"
    ]
    """<p>Details about an Amazon ECS cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvestigationResourceData:
    out: InvestigationResourceData = {}  # type: ignore[typeddict-item]
    if data.get("ec2Instance") is not None:
        import capo_guardduty.types.investigation_ec2_instance

        out["ec2_instance"] = (
            capo_guardduty.types.investigation_ec2_instance._deserialize_json(
                data["ec2Instance"]
            )
        )
    if data.get("lambdaFunction") is not None:
        import capo_guardduty.types.lambda_function

        out["lambda_function"] = capo_guardduty.types.lambda_function._deserialize_json(
            data["lambdaFunction"]
        )
    if data.get("rdsDbInstance") is not None:
        import capo_guardduty.types.rds_db_instance

        out["rds_db_instance"] = capo_guardduty.types.rds_db_instance._deserialize_json(
            data["rdsDbInstance"]
        )
    if data.get("rdsDbUser") is not None:
        import capo_guardduty.types.rds_db_user

        out["rds_db_user"] = capo_guardduty.types.rds_db_user._deserialize_json(
            data["rdsDbUser"]
        )
    if data.get("eksCluster") is not None:
        import capo_guardduty.types.investigation_eks_cluster

        out["eks_cluster"] = (
            capo_guardduty.types.investigation_eks_cluster._deserialize_json(
                data["eksCluster"]
            )
        )
    if data.get("ecsCluster") is not None:
        import capo_guardduty.types.investigation_ecs_cluster

        out["ecs_cluster"] = (
            capo_guardduty.types.investigation_ecs_cluster._deserialize_json(
                data["ecsCluster"]
            )
        )
    return out


def _redact_sensitive(value: InvestigationResourceData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ec2_instance" in value:
        import capo_guardduty.types.investigation_ec2_instance

        out["ec2_instance"] = (
            capo_guardduty.types.investigation_ec2_instance._redact_sensitive(
                value["ec2_instance"]
            )
        )
    return out
