"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.non_empty_string
    import capo_workspaces.types.tag_key_list


class DeleteTagsRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString"
    """<p>The identifier of the WorkSpaces resource. The supported resource types are WorkSpaces, registered directories, images, custom bundles, IP access control groups, connection aliases, agentic persona configurations, agentic contexts (Markdown content files for agents), WorkSpace-enforced policies, and agent-enforced policies.</p>"""
    tag_keys: "capo_workspaces.types.tag_key_list.TagKeyList"
    """<p>The tag keys.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTagsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.tag_key_list

    out["TagKeys"] = capo_workspaces.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteTagsRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.tag_key_list

    out["TagKeys"] = capo_workspaces.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
