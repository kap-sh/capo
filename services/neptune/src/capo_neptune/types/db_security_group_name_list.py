"""Generated from Smithy shape ``com.amazonaws.neptune#DBSecurityGroupNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune.types.string

DBSecurityGroupNameList: TypeAlias = list["capo_neptune.types.string.String"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DBSecurityGroupNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.DBSecurityGroupName.{n}", str(item)))


def _serialize_query_flat(
    value: DBSecurityGroupNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
