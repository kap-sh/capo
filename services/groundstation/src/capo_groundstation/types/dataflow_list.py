"""Generated from Smithy shape ``com.amazonaws.groundstation#DataflowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.dataflow_detail

DataflowList: TypeAlias = list[
    "capo_groundstation.types.dataflow_detail.DataflowDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataflowList:
    import capo_groundstation.types.dataflow_detail

    out: DataflowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.dataflow_detail._deserialize_json(item))
    return out
