"""Generated from Smithy shape ``com.amazonaws.elasticache#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.filter

FilterList: TypeAlias = list["capo_elasticache.types.filter.Filter"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.filter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.filter._serialize_query(item, pairs, f"{prefix}.{n}")
