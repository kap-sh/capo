"""Generated from Smithy shape ``com.amazonaws.rds#CreateDataGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group


class CreateDataGroupResult(TypedDict, closed=True):
    data_group: NotRequired["capo_rds.types.data_group.DataGroup"]


# --- awsQuery ser/de ---
def serialize_query(
    value: CreateDataGroupResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group" in value:
        import capo_rds.types.data_group

        capo_rds.types.data_group.serialize_query(
            value["data_group"], pairs, f"{key_prefix}DataGroup"
        )


def deserialize_query(el: Element) -> CreateDataGroupResult:
    out: CreateDataGroupResult = {}  # type: ignore[typeddict-item]
    child_data_group = el.find("DataGroup")
    if child_data_group is not None:
        import capo_rds.types.data_group

        out["data_group"] = capo_rds.types.data_group.deserialize_query(
            child_data_group
        )
    return out
