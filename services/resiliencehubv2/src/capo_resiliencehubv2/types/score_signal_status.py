"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreSignalStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a signal, based on whether the service has data for it.</p>"""
ScoreSignalStatus: TypeAlias = Literal[
    "SCORED",
    "INSUFFICIENT_DATA",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScoreSignalStatus) -> str:
    return value


def deserialize_json(data: str) -> ScoreSignalStatus:
    return cast(ScoreSignalStatus, data)
