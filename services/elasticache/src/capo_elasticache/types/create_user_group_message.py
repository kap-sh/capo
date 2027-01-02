"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateUserGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.string
    import capo_elasticache.types.tag_list
    import capo_elasticache.types.user_id_list_input


class CreateUserGroupMessage(TypedDict, closed=True):
    user_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the user group. This value is stored as a lowercase string.</p>"""
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>Sets the engine listed in a user group. The options are valkey or redis.</p>"""
    user_ids: NotRequired["capo_elasticache.types.user_id_list_input.UserIdListInput"]
    """<p>The list of user IDs that belong to the user group.</p>"""
    tags: NotRequired["capo_elasticache.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted. Available for Valkey and Redis OSS only.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateUserGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_group_id" in value:
        pairs.append((f"{key_prefix}UserGroupId", str(value["user_group_id"])))
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "user_ids" in value:
        import capo_elasticache.types.user_id_list_input

        capo_elasticache.types.user_id_list_input._serialize_query(
            value["user_ids"], pairs, f"{key_prefix}UserIds"
        )
    if "tags" in value:
        import capo_elasticache.types.tag_list

        capo_elasticache.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
