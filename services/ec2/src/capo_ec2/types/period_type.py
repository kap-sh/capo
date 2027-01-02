"""Generated from Smithy shape ``com.amazonaws.ec2#PeriodType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PeriodType: TypeAlias = Literal[
    "five-minutes",
    "fifteen-minutes",
    "one-hour",
    "three-hours",
    "one-day",
    "one-week",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PeriodType) -> str:
    return value


def _from_ec2_query_text(text: str) -> PeriodType:
    return cast(PeriodType, text)


def _serialize_ec2_query(
    value: PeriodType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> PeriodType:
    return _from_ec2_query_text(el.text or "")
