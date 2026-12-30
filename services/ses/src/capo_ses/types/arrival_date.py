"""Generated from Smithy shape ``com.amazonaws.ses#ArrivalDate``."""

import datetime
from typing import TypeAlias

ArrivalDate: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def to_query_text(value: ArrivalDate) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def serialize_query(
    value: ArrivalDate, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
