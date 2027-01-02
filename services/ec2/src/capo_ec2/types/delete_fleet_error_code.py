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
def _from_ec2_query_text(text: str) -> DeleteFleetErrorCode:
    return cast(DeleteFleetErrorCode, text)


def _deserialize_ec2_query(el: Element) -> DeleteFleetErrorCode:
    return _from_ec2_query_text(el.text or "")
