"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryAction``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkAclEntryAction: TypeAlias = Literal[
    "allow",
    "deny",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SecondaryNetworkAclEntryAction) -> str:
    return value


def _from_ec2_query_text(text: str) -> SecondaryNetworkAclEntryAction:
    return cast(SecondaryNetworkAclEntryAction, text)


def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryAction:
    return _from_ec2_query_text(el.text or "")
