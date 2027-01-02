"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyInstanceCreditSpecificationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.successful_instance_credit_specification_set
    import capo_ec2.types.unsuccessful_instance_credit_specification_set


class ModifyInstanceCreditSpecificationResult(TypedDict, closed=True):
    successful_instance_credit_specifications: NotRequired[
        "capo_ec2.types.successful_instance_credit_specification_set.SuccessfulInstanceCreditSpecificationSet"
    ]
    """<p>Information about the instances whose credit option for CPU usage was successfully modified.</p>"""
    unsuccessful_instance_credit_specifications: NotRequired[
        "capo_ec2.types.unsuccessful_instance_credit_specification_set.UnsuccessfulInstanceCreditSpecificationSet"
    ]
    """<p>Information about the instances whose credit option for CPU usage was not modified.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyInstanceCreditSpecificationResult:
    out: ModifyInstanceCreditSpecificationResult = {}  # type: ignore[typeddict-item]
    child_successful_instance_credit_specifications = el.find(
        "successfulInstanceCreditSpecificationSet"
    )
    if child_successful_instance_credit_specifications is not None:
        import capo_ec2.types.successful_instance_credit_specification_set

        out["successful_instance_credit_specifications"] = (
            capo_ec2.types.successful_instance_credit_specification_set._deserialize_ec2_query(
                child_successful_instance_credit_specifications
            )
        )
    child_unsuccessful_instance_credit_specifications = el.find(
        "unsuccessfulInstanceCreditSpecificationSet"
    )
    if child_unsuccessful_instance_credit_specifications is not None:
        import capo_ec2.types.unsuccessful_instance_credit_specification_set

        out["unsuccessful_instance_credit_specifications"] = (
            capo_ec2.types.unsuccessful_instance_credit_specification_set._deserialize_ec2_query(
                child_unsuccessful_instance_credit_specifications
            )
        )
    return out
