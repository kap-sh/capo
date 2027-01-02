"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ConnectorProvider``."""

from typing import Literal, TypeAlias, cast

ConnectorProvider: TypeAlias = Literal["AZURE",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ConnectorProvider:
    return cast(ConnectorProvider, data)
