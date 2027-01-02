"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteCacheSecurityGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class DeleteCacheSecurityGroupMessage(TypedDict, closed=True):
    cache_security_group_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the cache security group to delete.</p> <note> <p>You cannot delete the default security group.</p> </note>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteCacheSecurityGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cache_security_group_name" in value:
        pairs.append(
            (
                f"{key_prefix}CacheSecurityGroupName",
                str(value["cache_security_group_name"]),
            )
        )
