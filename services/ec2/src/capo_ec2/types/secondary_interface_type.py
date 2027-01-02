"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfaceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryInterfaceType: TypeAlias = Literal["secondary",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SecondaryInterfaceType) -> str:
    return value


def _from_ec2_query_text(text: str) -> SecondaryInterfaceType:
    return cast(SecondaryInterfaceType, text)


def _serialize_ec2_query(
    value: SecondaryInterfaceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SecondaryInterfaceType:
    return _from_ec2_query_text(el.text or "")
