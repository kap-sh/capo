"""Generated from Smithy shape ``com.amazonaws.apiportal#WorkloadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.workload

WorkloadList: TypeAlias = list["capo_apiportal.types.workload.Workload"]


# --- restJson1 ser/de ---
def serialize_json(value: WorkloadList) -> list:
    import capo_apiportal.types.workload

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.workload.serialize_json(item))
    return out


def deserialize_json(data: list) -> WorkloadList:
    import capo_apiportal.types.workload

    out: WorkloadList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.workload.deserialize_json(item))
    return out
