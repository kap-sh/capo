"""Generated from Smithy shape ``com.amazonaws.ec2#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.filter

FilterList: TypeAlias = list["capo_ec2.types.filter.Filter"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.filter

        capo_ec2.types.filter._serialize_ec2_query(item, pairs, f"{prefix}.{n}")
