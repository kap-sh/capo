"""Generated from Smithy shape ``com.amazonaws.memorydb#UpdateACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string
    import capo_memorydb.types.user_name_list_input


class UpdateACLRequest(TypedDict, closed=True):
    acl_name: "capo_memorydb.types.string.String"
    """<p>The name of the Access Control List.</p>"""
    user_names_to_add: NotRequired[
        "capo_memorydb.types.user_name_list_input.UserNameListInput"
    ]
    """<p>The list of users to add to the Access Control List.</p>"""
    user_names_to_remove: NotRequired[
        "capo_memorydb.types.user_name_list_input.UserNameListInput"
    ]
    """<p>The list of users to remove from the Access Control List.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    if "user_names_to_add" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNamesToAdd"] = (
            capo_memorydb.types.user_name_list_input._serialize_aws_json_1_1(
                value["user_names_to_add"]
            )
        )
    if "user_names_to_remove" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNamesToRemove"] = (
            capo_memorydb.types.user_name_list_input._serialize_aws_json_1_1(
                value["user_names_to_remove"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    if "user_names_to_add" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNamesToAdd"] = (
            capo_memorydb.types.user_name_list_input._serialize_cbor(
                value["user_names_to_add"]
            )
        )
    if "user_names_to_remove" in value:
        import capo_memorydb.types.user_name_list_input

        out["UserNamesToRemove"] = (
            capo_memorydb.types.user_name_list_input._serialize_cbor(
                value["user_names_to_remove"]
            )
        )
    return out
