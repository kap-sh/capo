"""Generated from Smithy shape ``com.amazonaws.ec2#DateTime``."""

import datetime
from typing import TypeAlias

from capo_ec2._protocol.xml import Element

DateTime: TypeAlias = datetime.datetime


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DateTime) -> str:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.isoformat().replace("+00:00", "Z")


def _from_ec2_query_text(text: str) -> DateTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _serialize_ec2_query(
    value: DateTime, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> DateTime:
    return _from_ec2_query_text(el.text or "")
