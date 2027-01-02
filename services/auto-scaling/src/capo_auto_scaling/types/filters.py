"""Generated from Smithy shape ``com.amazonaws.autoscaling#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.filter

Filters: TypeAlias = list["capo_auto_scaling.types.filter.Filter"]


# --- awsQuery ser/de ---
def _serialize_query(value: Filters, pairs: list[tuple[str, str]], prefix: str) -> None:
    import capo_auto_scaling.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.filter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: Filters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.filter._serialize_query(item, pairs, f"{prefix}.{n}")
