"""Generated from Smithy shape ``com.amazonaws.ec2#DataQueries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.data_query

DataQueries: TypeAlias = list["capo_ec2.types.data_query.DataQuery"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DataQueries, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.data_query

        capo_ec2.types.data_query._serialize_ec2_query(item, pairs, f"{prefix}.{n}")
