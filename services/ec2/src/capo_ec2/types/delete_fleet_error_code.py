"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteFleetErrorCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DeleteFleetErrorCode: TypeAlias = Literal[
    "fleetIdDoesNotExist",
    "fleetIdMalformed",
    "fleetNotInDeletableState",
    "unexpectedError",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> DeleteFleetErrorCode:
    return cast(DeleteFleetErrorCode, text)


def deserialize_ec2_query(el: Element) -> DeleteFleetErrorCode:
    return from_ec2_query_text(el.text or "")
