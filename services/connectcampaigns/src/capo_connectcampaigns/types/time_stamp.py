"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#TimeStamp``."""

import datetime
from typing import TypeAlias

"""Timestamp with no UTC offset or timezone"""
TimeStamp: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: TimeStamp) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")
