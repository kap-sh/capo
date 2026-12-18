"""Generated from Smithy shape ``com.amazonaws.connect#AssociateWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.workspace_id
    import capo_connect.types.workspace_resource_arn_list


class AssociateWorkspaceRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Amazon Connect instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    workspace_id: "capo_connect.types.workspace_id.WorkspaceId"
    """<p>The identifier of the workspace.</p>"""
    resource_arns: (
        "capo_connect.types.workspace_resource_arn_list.WorkspaceResourceArnList"
    )
    """<p>The Amazon Resource Names (ARNs) of the resources to associate with the workspace. Valid resource types are users and routing profiles.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateWorkspaceRequest) -> dict:
    out: dict = {}
    import capo_connect.types.workspace_resource_arn_list

    out["ResourceArns"] = capo_connect.types.workspace_resource_arn_list.serialize_json(
        value["resource_arns"]
    )
    return out


def deserialize_json(data: dict) -> AssociateWorkspaceRequest:
    out: AssociateWorkspaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("ResourceArns") is not None:
        import capo_connect.types.workspace_resource_arn_list

        out["resource_arns"] = (
            capo_connect.types.workspace_resource_arn_list.deserialize_json(
                data["ResourceArns"]
            )
        )
    else:
        out["resource_arns"] = []
    return out
