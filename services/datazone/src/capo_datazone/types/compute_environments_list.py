"""Generated from Smithy shape ``com.amazonaws.datazone#ComputeEnvironmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.compute_environments

ComputeEnvironmentsList: TypeAlias = list[
    "capo_datazone.types.compute_environments.ComputeEnvironments"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComputeEnvironmentsList) -> list:
    import capo_datazone.types.compute_environments

    out: list = []
    for item in value:
        out.append(capo_datazone.types.compute_environments._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ComputeEnvironmentsList:
    import capo_datazone.types.compute_environments

    out: ComputeEnvironmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.compute_environments._deserialize_json(item))
    return out
