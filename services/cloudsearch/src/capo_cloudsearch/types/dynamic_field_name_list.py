"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DynamicFieldNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch.types.dynamic_field_name

DynamicFieldNameList: TypeAlias = list[
    "capo_cloudsearch.types.dynamic_field_name.DynamicFieldName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DynamicFieldNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: DynamicFieldNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
