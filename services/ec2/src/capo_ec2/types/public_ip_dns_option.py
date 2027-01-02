"""Generated from Smithy shape ``com.amazonaws.ec2#PublicIpDnsOption``."""

from typing import Literal, TypeAlias

PublicIpDnsOption: TypeAlias = Literal[
    "public-dual-stack-dns-name",
    "public-ipv4-dns-name",
    "public-ipv6-dns-name",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: PublicIpDnsOption) -> str:
    return value


def _serialize_ec2_query(
    value: PublicIpDnsOption, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
