"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#AutomatedInteractionSummaryStatus``."""

from typing import Literal, TypeAlias, cast

AutomatedInteractionSummaryStatus: TypeAlias = Literal[
    "FAILED",
    "COMPLETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AutomatedInteractionSummaryStatus) -> str:
    return value


def deserialize_json(data: str) -> AutomatedInteractionSummaryStatus:
    return cast(AutomatedInteractionSummaryStatus, data)
