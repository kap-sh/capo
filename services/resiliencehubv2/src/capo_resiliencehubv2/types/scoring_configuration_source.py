"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoringConfigurationSource``."""

from typing import Literal, TypeAlias, cast

"""<p>The source of the active scoring configuration of an account.</p>"""
ScoringConfigurationSource: TypeAlias = Literal[
    "SELF",
    "ORG",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScoringConfigurationSource) -> str:
    return value


def deserialize_json(data: str) -> ScoringConfigurationSource:
    return cast(ScoringConfigurationSource, data)
