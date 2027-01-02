"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulInstanceCreditSpecificationItemError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.unsuccessful_instance_credit_specification_error_code


class UnsuccessfulInstanceCreditSpecificationItemError(TypedDict, closed=True):
    code: NotRequired[
        "capo_ec2.types.unsuccessful_instance_credit_specification_error_code.UnsuccessfulInstanceCreditSpecificationErrorCode"
    ]
    """<p>The error code.</p>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>The applicable error message.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> UnsuccessfulInstanceCreditSpecificationItemError:
    out: UnsuccessfulInstanceCreditSpecificationItemError = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        import capo_ec2.types.unsuccessful_instance_credit_specification_error_code

        out["code"] = (
            capo_ec2.types.unsuccessful_instance_credit_specification_error_code._deserialize_ec2_query(
                child_code
            )
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
