"""Generated from Smithy shape ``com.amazonaws.rds#TagSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.tag_specification

TagSpecificationList: TypeAlias = list[
    "capo_rds.types.tag_specification.TagSpecification"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagSpecificationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.tag_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.tag_specification._serialize_query(
            item, pairs, f"{prefix}.item.{n}"
        )


def _serialize_query_flat(
    value: TagSpecificationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.tag_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.tag_specification._serialize_query(item, pairs, f"{prefix}.{n}")
