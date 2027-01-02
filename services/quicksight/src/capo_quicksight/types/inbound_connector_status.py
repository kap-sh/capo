"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an inbound connector. Valid values are <code>ENABLED</code> and <code>DISABLED</code>.</p>"""
InboundConnectorStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InboundConnectorStatus) -> str:
    return value


def _deserialize_json(data: str) -> InboundConnectorStatus:
    return cast(InboundConnectorStatus, data)
