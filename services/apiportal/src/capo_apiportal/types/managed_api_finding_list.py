"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_finding

ManagedApiFindingList: TypeAlias = list[
    "capo_apiportal.types.managed_api_finding.ManagedApiFinding"
]


# --- restJson1 ser/de ---
def serialize_json(value: ManagedApiFindingList) -> list:
    import capo_apiportal.types.managed_api_finding

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.managed_api_finding.serialize_json(item))
    return out


def deserialize_json(data: list) -> ManagedApiFindingList:
    import capo_apiportal.types.managed_api_finding

    out: ManagedApiFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.managed_api_finding.deserialize_json(item))
    return out
