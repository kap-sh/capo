"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAddressesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.address_list


class DescribeAddressesResult(TypedDict, closed=True):
    addresses: NotRequired["capo_ec2.types.address_list.AddressList"]
    """<p>Information about the Elastic IP addresses.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeAddressesResult:
    out: DescribeAddressesResult = {}  # type: ignore[typeddict-item]
    child_addresses = el.find("addressesSet")
    if child_addresses is not None:
        import capo_ec2.types.address_list

        out["addresses"] = capo_ec2.types.address_list._deserialize_ec2_query(
            child_addresses
        )
    return out
