"""Generated from Smithy shape ``com.amazonaws.opensearch#AutoTuneDate``."""

import datetime
from typing import TypeAlias

"""<p>The timestamp of the Auto-Tune action scheduled for the domain.</p>"""
AutoTuneDate: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _deserialize_json(data: float) -> AutoTuneDate:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
