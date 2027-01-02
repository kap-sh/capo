"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyUserGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.string
    import capo_elasticache.types.user_id_list_input


class ModifyUserGroupMessage(TypedDict, closed=True):
    user_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the user group.</p>"""
    user_ids_to_add: NotRequired[
        "capo_elasticache.types.user_id_list_input.UserIdListInput"
    ]
    """<p>The list of user IDs to add to the user group.</p>"""
    user_ids_to_remove: NotRequired[
        "capo_elasticache.types.user_id_list_input.UserIdListInput"
    ]
    """<p>The list of user IDs to remove from the user group.</p>"""
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>Modifies the engine listed in a user group. The options are valkey or redis.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyUserGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_group_id" in value:
        pairs.append((f"{key_prefix}UserGroupId", str(value["user_group_id"])))
    if "user_ids_to_add" in value:
        import capo_elasticache.types.user_id_list_input

        capo_elasticache.types.user_id_list_input._serialize_query(
            value["user_ids_to_add"], pairs, f"{key_prefix}UserIdsToAdd"
        )
    if "user_ids_to_remove" in value:
        import capo_elasticache.types.user_id_list_input

        capo_elasticache.types.user_id_list_input._serialize_query(
            value["user_ids_to_remove"], pairs, f"{key_prefix}UserIdsToRemove"
        )
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
