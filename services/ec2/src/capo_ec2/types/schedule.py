"""Generated from Smithy shape ``com.amazonaws.ec2#Schedule``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

Schedule: TypeAlias = Literal["hourly",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: Schedule) -> str:
    return value


def _from_ec2_query_text(text: str) -> Schedule:
    return cast(Schedule, text)


def _serialize_ec2_query(
    value: Schedule, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> Schedule:
    return _from_ec2_query_text(el.text or "")
