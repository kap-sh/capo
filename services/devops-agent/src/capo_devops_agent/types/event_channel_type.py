"""Generated from Smithy shape ``com.amazonaws.devopsagent#EventChannelType``."""

from typing import Literal, TypeAlias

"""<p>Event Channel type</p>"""
EventChannelType: TypeAlias = Literal["webhook",]


# --- restJson1 ser/de ---
def _serialize_json(value: EventChannelType) -> str:
    return value
