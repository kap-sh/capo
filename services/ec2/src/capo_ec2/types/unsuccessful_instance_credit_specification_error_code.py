"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulInstanceCreditSpecificationErrorCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

UnsuccessfulInstanceCreditSpecificationErrorCode: TypeAlias = Literal[
    "InvalidInstanceID.Malformed",
    "InvalidInstanceID.NotFound",
    "IncorrectInstanceState",
    "InstanceCreditSpecification.NotSupported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> UnsuccessfulInstanceCreditSpecificationErrorCode:
    return cast(UnsuccessfulInstanceCreditSpecificationErrorCode, text)


def _deserialize_ec2_query(
    el: Element,
) -> UnsuccessfulInstanceCreditSpecificationErrorCode:
    return _from_ec2_query_text(el.text or "")
