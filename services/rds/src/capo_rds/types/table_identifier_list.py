"""Generated from Smithy shape ``com.amazonaws.rds#TableIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.table_identifier

TableIdentifierList: TypeAlias = list["capo_rds.types.table_identifier.TableIdentifier"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TableIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: TableIdentifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
