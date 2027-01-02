"""Generated from Smithy shape ``com.amazonaws.elasticache#ReplicationGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.string

ReplicationGroupIdList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReplicationGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ReplicationGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
