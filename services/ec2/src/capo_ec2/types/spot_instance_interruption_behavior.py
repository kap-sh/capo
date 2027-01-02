"""Generated from Smithy shape ``com.amazonaws.ec2#SpotInstanceInterruptionBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SpotInstanceInterruptionBehavior: TypeAlias = Literal[
    "hibernate",
    "stop",
    "terminate",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SpotInstanceInterruptionBehavior) -> str:
    return value


def _from_ec2_query_text(text: str) -> SpotInstanceInterruptionBehavior:
    return cast(SpotInstanceInterruptionBehavior, text)


def _serialize_ec2_query(
    value: SpotInstanceInterruptionBehavior, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SpotInstanceInterruptionBehavior:
    return _from_ec2_query_text(el.text or "")
