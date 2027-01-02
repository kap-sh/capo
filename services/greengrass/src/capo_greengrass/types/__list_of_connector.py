"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfConnector``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.connector

__listOfConnector: TypeAlias = list["capo_greengrass.types.connector.Connector"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfConnector) -> list:
    import capo_greengrass.types.connector

    out: list = []
    for item in value:
        out.append(capo_greengrass.types.connector._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfConnector:
    import capo_greengrass.types.connector

    out: __listOfConnector = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.connector._deserialize_json(item))
    return out
