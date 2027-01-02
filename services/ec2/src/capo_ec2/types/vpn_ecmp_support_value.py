"""Generated from Smithy shape ``com.amazonaws.ec2#VpnEcmpSupportValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpnEcmpSupportValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpnEcmpSupportValue) -> str:
    return value


def _from_ec2_query_text(text: str) -> VpnEcmpSupportValue:
    return cast(VpnEcmpSupportValue, text)


def _serialize_ec2_query(
    value: VpnEcmpSupportValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VpnEcmpSupportValue:
    return _from_ec2_query_text(el.text or "")
