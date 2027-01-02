"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDataGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group


class DeleteDataGroupResult(TypedDict, closed=True):
    data_group: NotRequired["capo_rds.types.data_group.DataGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteDataGroupResult:
    out: DeleteDataGroupResult = {}  # type: ignore[typeddict-item]
    child_data_group = el.find("DataGroup")
    if child_data_group is not None:
        import capo_rds.types.data_group

        out["data_group"] = capo_rds.types.data_group._deserialize_query(
            child_data_group
        )
    return out
