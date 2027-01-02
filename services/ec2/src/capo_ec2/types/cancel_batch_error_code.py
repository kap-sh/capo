"""Generated from Smithy shape ``com.amazonaws.ec2#CancelBatchErrorCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CancelBatchErrorCode: TypeAlias = Literal[
    "fleetRequestIdDoesNotExist",
    "fleetRequestIdMalformed",
    "fleetRequestNotInCancellableState",
    "unexpectedError",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CancelBatchErrorCode:
    return cast(CancelBatchErrorCode, text)


def _deserialize_ec2_query(el: Element) -> CancelBatchErrorCode:
    return _from_ec2_query_text(el.text or "")
