"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#EnablementStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The enablement status of scoring or of a signal.</p>"""
EnablementStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: EnablementStatus) -> str:
    return value


def deserialize_json(data: str) -> EnablementStatus:
    return cast(EnablementStatus, data)
