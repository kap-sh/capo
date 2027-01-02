"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeDateValue``."""

import datetime
from typing import TypeAlias

"""<p>A timestamp to compare a date attribute with.</p>"""
ContactAttributeDateValue: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeDateValue) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
