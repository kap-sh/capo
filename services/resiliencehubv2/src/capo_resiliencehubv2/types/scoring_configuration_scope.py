"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoringConfigurationScope``."""

from typing import Literal, TypeAlias, cast

"""<p>The scope of a scoring configuration.</p>"""
ScoringConfigurationScope: TypeAlias = Literal[
    "ACCOUNT",
    "ORG_STANDARD",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScoringConfigurationScope) -> str:
    return value


def deserialize_json(data: str) -> ScoringConfigurationScope:
    return cast(ScoringConfigurationScope, data)
