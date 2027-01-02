"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#TensorDataMapList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemakertrainingsessionruntime.types.tensor_data_map

TensorDataMapList: TypeAlias = list[
    "capo_sagemakertrainingsessionruntime.types.tensor_data_map.TensorDataMap"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TensorDataMapList:
    import capo_sagemakertrainingsessionruntime.types.tensor_data_map

    out: TensorDataMapList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemakertrainingsessionruntime.types.tensor_data_map._deserialize_json(
                item
            )
        )
    return out
