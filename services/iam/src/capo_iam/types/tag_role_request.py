"""Generated from Smithy shape ``com.amazonaws.iam#TagRoleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.role_name_type
    import capo_iam.types.tag_list_type


class TagRoleRequest(TypedDict, closed=True):
    role_name: "capo_iam.types.role_name_type.roleNameType"
    """<p>The name of the IAM role to which you want to add tags.</p> <p>This parameter accepts (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters that consist of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-</p>"""
    tags: "capo_iam.types.tag_list_type.tagListType"
    """<p>The list of tags that you want to attach to the IAM role. Each tag consists of a key name and an associated value.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagRoleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}RoleName", str(value["role_name"])))
    import capo_iam.types.tag_list_type

    capo_iam.types.tag_list_type._serialize_query(
        value["tags"], pairs, f"{key_prefix}Tags"
    )
