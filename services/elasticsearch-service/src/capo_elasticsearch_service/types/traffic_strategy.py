"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#TrafficStrategy``."""

from typing import Literal, TypeAlias

"""<p>The strategy used to shift traffic between the primary and cloned clusters.</p>"""
TrafficStrategy: TypeAlias = Literal["ShiftReadTrafficPercent",]


# --- restJson1 ser/de ---
def _serialize_json(value: TrafficStrategy) -> str:
    return value
