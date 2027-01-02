"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string
    import capo_memorydb.types.tag_list
    import capo_memorydb.types.user_name_list_input


class CreateACLRequest(TypedDict, closed=True):
    acl_name: "capo_memorydb.types.string.String"
    """<p>The name of the Access Control List.</p>"""
    user_names: NotRequired[
        "capo_memorydb.types.user_name_list_input.UserNameListInput"
    ]
    """<p>The list of users that belong to the Access Control List.</p>"""
    tags: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    if "user_names" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNames"] = (
            capo_memorydb.types.user_name_list_input._serialize_aws_json_1_1(
                value["user_names"]
            )
        )
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    if "user_names" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNames"] = capo_memorydb.types.user_name_list_input._serialize_cbor(
            value["user_names"]
        )
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_cbor(value["tags"])
    return out
