"""Generated from Smithy shape ``com.amazonaws.ec2#SpotInstanceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SpotInstanceType: TypeAlias = Literal[
    "one-time",
    "persistent",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SpotInstanceType) -> str:
    return value


def _from_ec2_query_text(text: str) -> SpotInstanceType:
    return cast(SpotInstanceType, text)


def _serialize_ec2_query(
    value: SpotInstanceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SpotInstanceType:
    return _from_ec2_query_text(el.text or "")
