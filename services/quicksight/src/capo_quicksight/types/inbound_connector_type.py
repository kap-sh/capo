"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an inbound connector. Valid values are the following:</p> <ul> <li> <p> <code>QUICK_DESKTOP</code>: The Quick Sight desktop application.</p> </li> </ul>"""
InboundConnectorType: TypeAlias = Literal["QUICK_DESKTOP",]


# --- restJson1 ser/de ---
def _serialize_json(value: InboundConnectorType) -> str:
    return value


def _deserialize_json(data: str) -> InboundConnectorType:
    return cast(InboundConnectorType, data)
