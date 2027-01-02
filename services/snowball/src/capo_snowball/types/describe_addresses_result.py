"""Generated from Smithy shape ``com.amazonaws.snowball#DescribeAddressesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.address_list
    import capo_snowball.types.string


class DescribeAddressesResult(TypedDict, closed=True):
    addresses: NotRequired["capo_snowball.types.address_list.AddressList"]
    """<p>The Snow device shipping addresses that were created for this account.</p>"""
    next_token: NotRequired["capo_snowball.types.string.String"]
    """<p>HTTP requests are stateless. If you use the automatically generated <code>NextToken</code> value in your next <code>DescribeAddresses</code> call, your list of returned addresses will start from this point in the array.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAddressesResult:
    out: DescribeAddressesResult = {}  # type: ignore[typeddict-item]
    if data.get("Addresses") is not None:
        import capo_snowball.types.address_list

        out["addresses"] = capo_snowball.types.address_list._deserialize_aws_json_1_1(
            data["Addresses"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeAddressesResult:
    out: DescribeAddressesResult = {}  # type: ignore[typeddict-item]
    if data.get("Addresses") is not None:
        import capo_snowball.types.address_list

        out["addresses"] = capo_snowball.types.address_list._deserialize_cbor(
            data["Addresses"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
