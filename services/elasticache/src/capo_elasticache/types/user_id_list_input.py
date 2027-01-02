"""Generated from Smithy shape ``com.amazonaws.elasticache#UserIdListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.user_id

UserIdListInput: TypeAlias = list["capo_elasticache.types.user_id.UserId"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: UserIdListInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: UserIdListInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
