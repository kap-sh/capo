"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolSourceResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPoolSourceResourceType: TypeAlias = Literal["vpc",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: IpamPoolSourceResourceType) -> str:
    return value


def _from_ec2_query_text(text: str) -> IpamPoolSourceResourceType:
    return cast(IpamPoolSourceResourceType, text)


def _serialize_ec2_query(
    value: IpamPoolSourceResourceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> IpamPoolSourceResourceType:
    return _from_ec2_query_text(el.text or "")
