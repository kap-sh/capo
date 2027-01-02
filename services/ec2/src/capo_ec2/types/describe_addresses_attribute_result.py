"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAddressesAttributeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.address_set
    import capo_ec2.types.next_token


class DescribeAddressesAttributeResult(TypedDict, closed=True):
    addresses: NotRequired["capo_ec2.types.address_set.AddressSet"]
    """<p>Information about the IP addresses.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeAddressesAttributeResult:
    out: DescribeAddressesAttributeResult = {}  # type: ignore[typeddict-item]
    child_addresses = el.find("addressSet")
    if child_addresses is not None:
        import capo_ec2.types.address_set

        out["addresses"] = capo_ec2.types.address_set._deserialize_ec2_query(
            child_addresses
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
