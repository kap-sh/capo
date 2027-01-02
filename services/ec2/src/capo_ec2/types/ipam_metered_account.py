"""Generated from Smithy shape ``com.amazonaws.ec2#IpamMeteredAccount``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamMeteredAccount: TypeAlias = Literal[
    "ipam-owner",
    "resource-owner",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: IpamMeteredAccount) -> str:
    return value


def _from_ec2_query_text(text: str) -> IpamMeteredAccount:
    return cast(IpamMeteredAccount, text)


def _serialize_ec2_query(
    value: IpamMeteredAccount, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> IpamMeteredAccount:
    return _from_ec2_query_text(el.text or "")
