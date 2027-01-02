"""Generated from Smithy shape ``com.amazonaws.ec2#PlatformValues``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PlatformValues: TypeAlias = Literal["Windows",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PlatformValues) -> str:
    return value


def _from_ec2_query_text(text: str) -> PlatformValues:
    return cast(PlatformValues, text)


def _serialize_ec2_query(
    value: PlatformValues, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> PlatformValues:
    return _from_ec2_query_text(el.text or "")
