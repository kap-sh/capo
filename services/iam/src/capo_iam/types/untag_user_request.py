"""Generated from Smithy shape ``com.amazonaws.iam#UntagUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.existing_user_name_type
    import capo_iam.types.tag_key_list_type


class UntagUserRequest(TypedDict, closed=True):
    user_name: "capo_iam.types.existing_user_name_type.existingUserNameType"
    """<p>The name of the IAM user from which you want to remove tags.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-</p>"""
    tag_keys: "capo_iam.types.tag_key_list_type.tagKeyListType"
    """<p>A list of key names as a simple array of strings. The tags with matching keys are removed from the specified user.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UntagUserRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}UserName", str(value["user_name"])))
    import capo_iam.types.tag_key_list_type

    capo_iam.types.tag_key_list_type._serialize_query(
        value["tag_keys"], pairs, f"{key_prefix}TagKeys"
    )
