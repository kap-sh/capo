"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#IncludeDeletedBackTo``."""

import datetime
from typing import TypeAlias

IncludeDeletedBackTo: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _to_query_text(value: IncludeDeletedBackTo) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _serialize_query(
    value: IncludeDeletedBackTo, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
