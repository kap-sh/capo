"""Generated from Smithy shape ``com.amazonaws.ec2#WeekDay``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

WeekDay: TypeAlias = Literal[
    "sunday",
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: WeekDay) -> str:
    return value


def _from_ec2_query_text(text: str) -> WeekDay:
    return cast(WeekDay, text)


def _serialize_ec2_query(
    value: WeekDay, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> WeekDay:
    return _from_ec2_query_text(el.text or "")
