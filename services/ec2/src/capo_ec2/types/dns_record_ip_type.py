"""Generated from Smithy shape ``com.amazonaws.ec2#DnsRecordIpType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DnsRecordIpType: TypeAlias = Literal[
    "ipv4",
    "dualstack",
    "ipv6",
    "service-defined",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: DnsRecordIpType) -> str:
    return value


def _from_ec2_query_text(text: str) -> DnsRecordIpType:
    return cast(DnsRecordIpType, text)


def _serialize_ec2_query(
    value: DnsRecordIpType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> DnsRecordIpType:
    return _from_ec2_query_text(el.text or "")
