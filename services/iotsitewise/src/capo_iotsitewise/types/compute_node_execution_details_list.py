"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputeNodeExecutionDetailsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.compute_node_execution_details

ComputeNodeExecutionDetailsList: TypeAlias = list[
    "capo_iotsitewise.types.compute_node_execution_details.ComputeNodeExecutionDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComputeNodeExecutionDetailsList:
    import capo_iotsitewise.types.compute_node_execution_details

    out: ComputeNodeExecutionDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.compute_node_execution_details._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ComputeNodeExecutionDetailsList) -> list[Any]:
    import capo_iotsitewise.types.compute_node_execution_details

    return [
        capo_iotsitewise.types.compute_node_execution_details._redact_sensitive(item)
        for item in value
    ]
