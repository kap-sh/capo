"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeImageAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.image_associated_resource_type_list
    import capo_workspaces.types.workspace_image_id


class DescribeImageAssociationsRequest(TypedDict, closed=True):
    image_id: "capo_workspaces.types.workspace_image_id.WorkspaceImageId"
    """<p>The identifier of the image.</p>"""
    associated_resource_types: "capo_workspaces.types.image_associated_resource_type_list.ImageAssociatedResourceTypeList"
    """<p>The resource types of the associated resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeImageAssociationsRequest) -> dict:
    out: dict = {}
    out["ImageId"] = value["image_id"]
    import capo_workspaces.types.image_associated_resource_type_list

    out["AssociatedResourceTypes"] = (
        capo_workspaces.types.image_associated_resource_type_list._serialize_aws_json_1_1(
            value["associated_resource_types"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeImageAssociationsRequest) -> dict:
    out: dict = {}
    out["ImageId"] = value["image_id"]
    import capo_workspaces.types.image_associated_resource_type_list

    out["AssociatedResourceTypes"] = (
        capo_workspaces.types.image_associated_resource_type_list._serialize_cbor(
            value["associated_resource_types"]
        )
    )
    return out
