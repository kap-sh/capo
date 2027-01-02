"""Generated from Smithy shape ``com.amazonaws.redshift#TagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.string

TagValueList: TypeAlias = list["capo_redshift.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagValueList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.TagValue.{n}", str(item)))


def _serialize_query_flat(
    value: TagValueList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
