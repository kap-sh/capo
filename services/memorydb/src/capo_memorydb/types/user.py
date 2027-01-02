"""Generated from Smithy shape ``com.amazonaws.memorydb#User``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.acl_name_list
    import capo_memorydb.types.authentication
    import capo_memorydb.types.string


class User(TypedDict, closed=True):
    name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the user</p>"""
    status: NotRequired["capo_memorydb.types.string.String"]
    """<p>Indicates the user status. Can be "active", "modifying" or "deleting".</p>"""
    access_string: NotRequired["capo_memorydb.types.string.String"]
    """<p>Access permissions string used for this user.</p>"""
    acl_names: NotRequired["capo_memorydb.types.acl_name_list.ACLNameList"]
    """<p>The names of the Access Control Lists to which the user belongs</p>"""
    minimum_engine_version: NotRequired["capo_memorydb.types.string.String"]
    """<p>The minimum engine version supported for the user</p>"""
    authentication: NotRequired["capo_memorydb.types.authentication.Authentication"]
    """<p>Denotes whether the user requires a password to authenticate.</p>"""
    arn: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the user. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("AccessString") is not None:
        out["access_string"] = data["AccessString"]
    if data.get("ACLNames") is not None:
        import capo_memorydb.types.acl_name_list

        out["acl_names"] = capo_memorydb.types.acl_name_list._deserialize_aws_json_1_1(
            data["ACLNames"]
        )
    if data.get("MinimumEngineVersion") is not None:
        out["minimum_engine_version"] = data["MinimumEngineVersion"]
    if data.get("Authentication") is not None:
        import capo_memorydb.types.authentication

        out["authentication"] = (
            capo_memorydb.types.authentication._deserialize_aws_json_1_1(
                data["Authentication"]
            )
        )
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("AccessString") is not None:
        out["access_string"] = data["AccessString"]
    if data.get("ACLNames") is not None:
        import capo_memorydb.types.acl_name_list

        out["acl_names"] = capo_memorydb.types.acl_name_list._deserialize_cbor(
            data["ACLNames"]
        )
    if data.get("MinimumEngineVersion") is not None:
        out["minimum_engine_version"] = data["MinimumEngineVersion"]
    if data.get("Authentication") is not None:
        import capo_memorydb.types.authentication

        out["authentication"] = capo_memorydb.types.authentication._deserialize_cbor(
            data["Authentication"]
        )
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    return out
