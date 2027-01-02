"""Generated from Smithy shape ``com.amazonaws.elasticache#UserGroupsUpdateStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.user_group_id_list


class UserGroupsUpdateStatus(TypedDict, closed=True):
    user_group_ids_to_add: NotRequired[
        "capo_elasticache.types.user_group_id_list.UserGroupIdList"
    ]
    """<p>The ID of the user group to add.</p>"""
    user_group_ids_to_remove: NotRequired[
        "capo_elasticache.types.user_group_id_list.UserGroupIdList"
    ]
    """<p>The ID of the user group to remove.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UserGroupsUpdateStatus:
    out: UserGroupsUpdateStatus = {}  # type: ignore[typeddict-item]
    child_user_group_ids_to_add = el.find("UserGroupIdsToAdd")
    if child_user_group_ids_to_add is not None:
        import capo_elasticache.types.user_group_id_list

        out["user_group_ids_to_add"] = (
            capo_elasticache.types.user_group_id_list._deserialize_query(
                child_user_group_ids_to_add
            )
        )
    child_user_group_ids_to_remove = el.find("UserGroupIdsToRemove")
    if child_user_group_ids_to_remove is not None:
        import capo_elasticache.types.user_group_id_list

        out["user_group_ids_to_remove"] = (
            capo_elasticache.types.user_group_id_list._deserialize_query(
                child_user_group_ids_to_remove
            )
        )
    return out
