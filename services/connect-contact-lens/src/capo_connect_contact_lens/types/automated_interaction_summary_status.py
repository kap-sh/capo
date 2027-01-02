"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#AutomatedInteractionSummaryStatus``."""

from typing import Literal, TypeAlias, cast

AutomatedInteractionSummaryStatus: TypeAlias = Literal[
    "FAILED",
    "COMPLETED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutomatedInteractionSummaryStatus:
    return cast(AutomatedInteractionSummaryStatus, data)
