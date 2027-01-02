"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.access_string
    import capo_memorydb.types.authentication_mode
    import capo_memorydb.types.tag_list
    import capo_memorydb.types.user_name


class CreateUserRequest(TypedDict, closed=True):
    user_name: "capo_memorydb.types.user_name.UserName"
    """<p>The name of the user. This value must be unique as it also serves as the user identifier.</p>"""
    authentication_mode: "capo_memorydb.types.authentication_mode.AuthenticationMode"
    """<p>Denotes the user's authentication properties, such as whether it requires a password to authenticate.</p>"""
    access_string: "capo_memorydb.types.access_string.AccessString"
    """<p>Access permissions string used for this user.</p>"""
    tags: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateUserRequest) -> dict:
    out: dict = {}
    out["UserName"] = value["user_name"]
    import capo_memorydb.types.authentication_mode

    out["AuthenticationMode"] = (
        capo_memorydb.types.authentication_mode._serialize_aws_json_1_1(
            value["authentication_mode"]
        )
    )
    out["AccessString"] = value["access_string"]
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateUserRequest) -> dict:
    out: dict = {}
    out["UserName"] = value["user_name"]
    import capo_memorydb.types.authentication_mode

    out["AuthenticationMode"] = capo_memorydb.types.authentication_mode._serialize_cbor(
        value["authentication_mode"]
    )
    out["AccessString"] = value["access_string"]
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_cbor(value["tags"])
    return out
