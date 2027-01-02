"""Generated from Smithy shape ``com.amazonaws.mgn#ConnectorsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.connector

ConnectorsList: TypeAlias = list["capo_mgn.types.connector.Connector"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorsList:
    import capo_mgn.types.connector

    out: ConnectorsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.connector._deserialize_json(item))
    return out


def _redact_sensitive(value: ConnectorsList) -> list[Any]:
    import capo_mgn.types.connector

    return [capo_mgn.types.connector._redact_sensitive(item) for item in value]
