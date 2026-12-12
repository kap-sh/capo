"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreBand``."""

from typing import Literal, TypeAlias, cast

"""<p>The band that a resilience score falls into.</p>"""
ScoreBand: TypeAlias = Literal[
    "GOOD",
    "FAIR",
    "NEEDS_ATTENTION",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScoreBand) -> str:
    return value


def deserialize_json(data: str) -> ScoreBand:
    return cast(ScoreBand, data)
