"""Generated from Smithy shape ``com.amazonaws.ec2#AddressTransferStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AddressTransferStatus: TypeAlias = Literal[
    "pending",
    "disabled",
    "accepted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AddressTransferStatus:
    return cast(AddressTransferStatus, text)


def _deserialize_ec2_query(el: Element) -> AddressTransferStatus:
    return _from_ec2_query_text(el.text or "")
