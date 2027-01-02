"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicRegion``."""

from typing import Literal, TypeAlias, cast

"""<p>The NewRelic region (determines API endpoint).</p>"""
NewRelicRegion: TypeAlias = Literal[
    "US",
    "EU",
    "JP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicRegion) -> str:
    return value


def _deserialize_json(data: str) -> NewRelicRegion:
    return cast(NewRelicRegion, data)
