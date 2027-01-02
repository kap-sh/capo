"""Generated from Smithy shape ``com.amazonaws.autoscaling#TimestampType``."""

import datetime
from typing import TypeAlias

from capo_auto_scaling._protocol.xml import Element

TimestampType: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _to_query_text(value: TimestampType) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _from_query_text(text: str) -> TimestampType:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _serialize_query(
    value: TimestampType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TimestampType:
    return _from_query_text(el.text or "")
