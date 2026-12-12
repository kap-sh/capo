"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_association_status
    import capo_sagemaker.types.sage_maker_resource_name


class ResourceAssociation(TypedDict, closed=True):
    target_resource: NotRequired[
        "capo_sagemaker.types.sage_maker_resource_name.SageMakerResourceName"
    ]
    """<p>The target resource that the training plan is associated with.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.resource_association_status.ResourceAssociationStatus"
    ]
    """<p>The status of the association:</p> <ul> <li> <p> <code>Pending</code>: SageMaker is associating the plan with the target resource. This can take several minutes.</p> </li> <li> <p> <code>Active</code>: The target resource can use the plan's capacity.</p> </li> <li> <p> <code>Failed</code>: The association didn't complete. You can try again.</p> </li> <li> <p> <code>Deleting</code>: SageMaker is removing the target resource from the plan.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ResourceAssociation) -> dict:
    out: dict = {}
    if "target_resource" in value:
        import capo_sagemaker.types.sage_maker_resource_name

        out["TargetResource"] = (
            capo_sagemaker.types.sage_maker_resource_name.serialize_aws_json_1_1(
                value["target_resource"]
            )
        )
    if "status" in value:
        import capo_sagemaker.types.resource_association_status

        out["Status"] = (
            capo_sagemaker.types.resource_association_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ResourceAssociation:
    out: ResourceAssociation = {}  # type: ignore[typeddict-item]
    if data.get("TargetResource") is not None:
        import capo_sagemaker.types.sage_maker_resource_name

        out["target_resource"] = (
            capo_sagemaker.types.sage_maker_resource_name.deserialize_aws_json_1_1(
                data["TargetResource"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.resource_association_status

        out["status"] = (
            capo_sagemaker.types.resource_association_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
