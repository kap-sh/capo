"""Generated from Smithy shape ``com.amazonaws.securityagent#EndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.endpoint

EndpointList: TypeAlias = list["capo_securityagent.types.endpoint.Endpoint"]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointList) -> list:
    import capo_securityagent.types.endpoint

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.endpoint._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EndpointList:
    import capo_securityagent.types.endpoint

    out: EndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.endpoint._deserialize_json(item))
    return out
