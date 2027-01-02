"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAddressTransfersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.address_transfer_list
    import capo_ec2.types.string


class DescribeAddressTransfersResult(TypedDict, closed=True):
    address_transfers: NotRequired[
        "capo_ec2.types.address_transfer_list.AddressTransferList"
    ]
    """<p>The Elastic IP address transfer.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Specify the pagination token from a previous request to retrieve the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeAddressTransfersResult:
    out: DescribeAddressTransfersResult = {}  # type: ignore[typeddict-item]
    child_address_transfers = el.find("addressTransferSet")
    if child_address_transfers is not None:
        import capo_ec2.types.address_transfer_list

        out["address_transfers"] = (
            capo_ec2.types.address_transfer_list._deserialize_ec2_query(
                child_address_transfers
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
