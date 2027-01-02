"""Generated from Smithy shape ``com.amazonaws.ec2#StatisticType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

StatisticType: TypeAlias = Literal["p50",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: StatisticType) -> str:
    return value


def _from_ec2_query_text(text: str) -> StatisticType:
    return cast(StatisticType, text)


def _serialize_ec2_query(
    value: StatisticType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> StatisticType:
    return _from_ec2_query_text(el.text or "")
