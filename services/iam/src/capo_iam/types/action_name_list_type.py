"""Generated from Smithy shape ``com.amazonaws.iam#ActionNameListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.action_name_type

ActionNameListType: TypeAlias = list["capo_iam.types.action_name_type.ActionNameType"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ActionNameListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ActionNameListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
