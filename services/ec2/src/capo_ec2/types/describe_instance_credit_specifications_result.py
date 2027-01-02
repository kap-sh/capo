"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeInstanceCreditSpecificationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_credit_specification_list
    import capo_ec2.types.string


class DescribeInstanceCreditSpecificationsResult(TypedDict, closed=True):
    instance_credit_specifications: NotRequired[
        "capo_ec2.types.instance_credit_specification_list.InstanceCreditSpecificationList"
    ]
    """<p>Information about the credit option for CPU usage of an instance.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeInstanceCreditSpecificationsResult:
    out: DescribeInstanceCreditSpecificationsResult = {}  # type: ignore[typeddict-item]
    child_instance_credit_specifications = el.find("instanceCreditSpecificationSet")
    if child_instance_credit_specifications is not None:
        import capo_ec2.types.instance_credit_specification_list

        out["instance_credit_specifications"] = (
            capo_ec2.types.instance_credit_specification_list._deserialize_ec2_query(
                child_instance_credit_specifications
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
