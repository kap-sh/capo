"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisTimeInstant``."""

import datetime
from typing import TypeAlias

RealTimeContactAnalysisTimeInstant: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RealTimeContactAnalysisTimeInstant:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
