"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolNetworkOperationTasksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.get_sol_network_operation_task_details

GetSolNetworkOperationTasksList: TypeAlias = list[
    "capo_tnb.types.get_sol_network_operation_task_details.GetSolNetworkOperationTaskDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetSolNetworkOperationTasksList:
    import capo_tnb.types.get_sol_network_operation_task_details

    out: GetSolNetworkOperationTasksList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_tnb.types.get_sol_network_operation_task_details._deserialize_json(
                item
            )
        )
    return out
