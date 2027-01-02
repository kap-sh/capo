"""Generated from Smithy shape ``com.amazonaws.workspaces#ImageResourceAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.association_state
    import capo_workspaces.types.association_state_reason
    import capo_workspaces.types.image_associated_resource_type
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workspace_image_id


class ImageResourceAssociation(TypedDict, closed=True):
    associated_resource_id: NotRequired[
        "capo_workspaces.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the associated resource.</p>"""
    associated_resource_type: NotRequired[
        "capo_workspaces.types.image_associated_resource_type.ImageAssociatedResourceType"
    ]
    """<p>The resource type of the associated resources.</p>"""
    created: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time the association is created.</p>"""
    last_updated_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time the association status was last updated.</p>"""
    image_id: NotRequired["capo_workspaces.types.workspace_image_id.WorkspaceImageId"]
    """<p>The identifier of the image.</p>"""
    state: NotRequired["capo_workspaces.types.association_state.AssociationState"]
    """<p>The status of the image resource association.</p>"""
    state_reason: NotRequired[
        "capo_workspaces.types.association_state_reason.AssociationStateReason"
    ]
    """<p>The reason the association deployment failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageResourceAssociation:
    out: ImageResourceAssociation = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedResourceId") is not None:
        out["associated_resource_id"] = data["AssociatedResourceId"]
    if data.get("AssociatedResourceType") is not None:
        import capo_workspaces.types.image_associated_resource_type

        out["associated_resource_type"] = (
            capo_workspaces.types.image_associated_resource_type._deserialize_aws_json_1_1(
                data["AssociatedResourceType"]
            )
        )
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
            data["Created"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("State") is not None:
        import capo_workspaces.types.association_state

        out["state"] = (
            capo_workspaces.types.association_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateReason") is not None:
        import capo_workspaces.types.association_state_reason

        out["state_reason"] = (
            capo_workspaces.types.association_state_reason._deserialize_aws_json_1_1(
                data["StateReason"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ImageResourceAssociation:
    out: ImageResourceAssociation = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedResourceId") is not None:
        out["associated_resource_id"] = data["AssociatedResourceId"]
    if data.get("AssociatedResourceType") is not None:
        import capo_workspaces.types.image_associated_resource_type

        out["associated_resource_type"] = (
            capo_workspaces.types.image_associated_resource_type._deserialize_cbor(
                data["AssociatedResourceType"]
            )
        )
    if data.get("Created") is not None:
        import capo_workspaces.types.timestamp

        out["created"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["Created"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_workspaces.types.timestamp

        out["last_updated_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["LastUpdatedTime"]
        )
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("State") is not None:
        import capo_workspaces.types.association_state

        out["state"] = capo_workspaces.types.association_state._deserialize_cbor(
            data["State"]
        )
    if data.get("StateReason") is not None:
        import capo_workspaces.types.association_state_reason

        out["state_reason"] = (
            capo_workspaces.types.association_state_reason._deserialize_cbor(
                data["StateReason"]
            )
        )
    return out
