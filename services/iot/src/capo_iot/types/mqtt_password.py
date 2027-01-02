"""Generated from Smithy shape ``com.amazonaws.iot#MqttPassword``."""

import base64
from typing import TypeAlias

MqttPassword: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: MqttPassword) -> str:
    return base64.b64encode(value).decode("ascii")
