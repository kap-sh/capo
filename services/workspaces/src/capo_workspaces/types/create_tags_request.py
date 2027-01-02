"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.tag_list


class CreateTagsRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString"
    """<p>The identifier of the WorkSpaces resource. The supported resource types are WorkSpaces, registered directories, images, custom bundles, IP access control groups, connection aliases, agentic persona configurations, agentic contexts (Markdown content files for agents), WorkSpace-enforced policies, and agent-enforced policies.</p>"""
    tags: "capo_workspaces.types.tag_list.TagList"
    """<p>The tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTagsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.tag_list

    out["Tags"] = capo_workspaces.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateTagsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.tag_list

    out["Tags"] = capo_workspaces.types.tag_list._serialize_cbor(value["tags"])
    return out
