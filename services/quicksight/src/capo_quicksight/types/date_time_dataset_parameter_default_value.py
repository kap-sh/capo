"""Generated from Smithy shape ``com.amazonaws.quicksight#DateTimeDatasetParameterDefaultValue``."""

import datetime
from typing import TypeAlias

"""<p>The default value for the date time parameter.</p>"""
DateTimeDatasetParameterDefaultValue: TypeAlias = datetime.datetime


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeDatasetParameterDefaultValue) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_json(data: float) -> DateTimeDatasetParameterDefaultValue:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
