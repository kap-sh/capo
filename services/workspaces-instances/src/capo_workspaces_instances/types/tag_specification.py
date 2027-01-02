"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#TagSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.resource_type_enum
    import capo_workspaces_instances.types.tag_list


class TagSpecification(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_workspaces_instances.types.resource_type_enum.ResourceTypeEnum"
    ]
    """<p>Type of resource being tagged.</p>"""
    tags: NotRequired["capo_workspaces_instances.types.tag_list.TagList"]
    """<p>Collection of tags for the specified resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagSpecification) -> dict:
    out: dict = {}
    if "resource_type" in value:
        import capo_workspaces_instances.types.resource_type_enum

        out["ResourceType"] = (
            capo_workspaces_instances.types.resource_type_enum._serialize_aws_json_1_0(
                value["resource_type"]
            )
        )
    if "tags" in value:
        import capo_workspaces_instances.types.tag_list

        out["Tags"] = capo_workspaces_instances.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagSpecification) -> dict:
    out: dict = {}
    if "resource_type" in value:
        import capo_workspaces_instances.types.resource_type_enum

        out["ResourceType"] = (
            capo_workspaces_instances.types.resource_type_enum._serialize_cbor(
                value["resource_type"]
            )
        )
    if "tags" in value:
        import capo_workspaces_instances.types.tag_list

        out["Tags"] = capo_workspaces_instances.types.tag_list._serialize_cbor(
            value["tags"]
        )
    return out
