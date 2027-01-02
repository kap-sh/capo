"""Generated from Smithy shape ``com.amazonaws.ec2#IpamTier``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamTier: TypeAlias = Literal[
    "free",
    "advanced",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: IpamTier) -> str:
    return value


def _from_ec2_query_text(text: str) -> IpamTier:
    return cast(IpamTier, text)


def _serialize_ec2_query(
    value: IpamTier, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> IpamTier:
    return _from_ec2_query_text(el.text or "")
