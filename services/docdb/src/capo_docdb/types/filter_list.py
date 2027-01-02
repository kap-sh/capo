"""Generated from Smithy shape ``com.amazonaws.docdb#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb.types.filter

FilterList: TypeAlias = list["capo_docdb.types.filter.Filter"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_docdb.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_docdb.types.filter._serialize_query(item, pairs, f"{prefix}.Filter.{n}")


def _serialize_query_flat(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_docdb.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_docdb.types.filter._serialize_query(item, pairs, f"{prefix}.{n}")
