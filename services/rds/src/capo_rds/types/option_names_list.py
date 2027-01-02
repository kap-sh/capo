"""Generated from Smithy shape ``com.amazonaws.rds#OptionNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.string

OptionNamesList: TypeAlias = list["capo_rds.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptionNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: OptionNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
