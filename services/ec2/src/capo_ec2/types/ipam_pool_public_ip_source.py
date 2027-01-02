"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolPublicIpSource``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolPublicIpSource: TypeAlias = Literal[
    "amazon",
    "byoip",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: IpamPoolPublicIpSource) -> str:
    return value


def _from_ec2_query_text(text: str) -> IpamPoolPublicIpSource:
    return cast(IpamPoolPublicIpSource, text)


def _serialize_ec2_query(
    value: IpamPoolPublicIpSource, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> IpamPoolPublicIpSource:
    return _from_ec2_query_text(el.text or "")
