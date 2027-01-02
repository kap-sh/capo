"""Generated from Smithy shape ``com.amazonaws.elasticache#User``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.authentication
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.string
    import capo_elasticache.types.user_group_id_list


class User(TypedDict, closed=True):
    user_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the user.</p>"""
    user_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The username of the user.</p>"""
    status: NotRequired["capo_elasticache.types.string.String"]
    """<p>Indicates the user status. Can be "active", "modifying" or "deleting".</p>"""
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>The options are valkey or redis.</p>"""
    minimum_engine_version: NotRequired["capo_elasticache.types.string.String"]
    """<p>The minimum engine version required, which is Redis OSS 6.0</p>"""
    access_string: NotRequired["capo_elasticache.types.string.String"]
    """<p>Access permissions string used for this user.</p>"""
    user_group_ids: NotRequired[
        "capo_elasticache.types.user_group_id_list.UserGroupIdList"
    ]
    """<p>Returns a list of the user group IDs the user belongs to.</p>"""
    authentication: NotRequired["capo_elasticache.types.authentication.Authentication"]
    """<p>Denotes whether the user requires a password to authenticate.</p>"""
    arn: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the user.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    child_user_id = el.find("UserId")
    if child_user_id is not None:
        out["user_id"] = str(child_user_id.text or "")
    child_user_name = el.find("UserName")
    if child_user_name is not None:
        out["user_name"] = str(child_user_name.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    child_minimum_engine_version = el.find("MinimumEngineVersion")
    if child_minimum_engine_version is not None:
        out["minimum_engine_version"] = str(child_minimum_engine_version.text or "")
    child_access_string = el.find("AccessString")
    if child_access_string is not None:
        out["access_string"] = str(child_access_string.text or "")
    child_user_group_ids = el.find("UserGroupIds")
    if child_user_group_ids is not None:
        import capo_elasticache.types.user_group_id_list

        out["user_group_ids"] = (
            capo_elasticache.types.user_group_id_list._deserialize_query(
                child_user_group_ids
            )
        )
    child_authentication = el.find("Authentication")
    if child_authentication is not None:
        import capo_elasticache.types.authentication

        out["authentication"] = (
            capo_elasticache.types.authentication._deserialize_query(
                child_authentication
            )
        )
    child_arn = el.find("ARN")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    return out
