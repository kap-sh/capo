"""Generated from Smithy shape ``com.amazonaws.appmonetization#FreeTierStatusSource``."""

from typing import Literal, TypeAlias, cast

"""Where `FreeTierOutcome.status` came from."""
FreeTierStatusSource: TypeAlias = Literal[
    "REQUESTED",
    "SEGMENT_DEFAULT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> FreeTierStatusSource:
    return cast(FreeTierStatusSource, data)
