"""Generated from Smithy shape ``com.amazonaws.elasticache#PreferredOutpostArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.string

PreferredOutpostArnList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: PreferredOutpostArnList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.PreferredOutpostArn.{n}", str(item)))


def _serialize_query_flat(
    value: PreferredOutpostArnList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
