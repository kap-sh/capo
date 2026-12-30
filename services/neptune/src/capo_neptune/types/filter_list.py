"""Generated from Smithy shape ``com.amazonaws.neptune#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune.types.filter

FilterList: TypeAlias = list["capo_neptune.types.filter.Filter"]


# --- awsQuery ser/de ---
def serialize_query(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_neptune.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.filter.serialize_query(item, pairs, f"{prefix}.Filter.{n}")


def serialize_query_flat(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_neptune.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.filter.serialize_query(item, pairs, f"{prefix}.{n}")
