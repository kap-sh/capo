"""Generated from Smithy shape ``com.amazonaws.mailmanager#GetMemberOfAddressListRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.address
    import capo_mailmanager.types.address_list_id


class GetMemberOfAddressListRequest(TypedDict, closed=True):
    address_list_id: "capo_mailmanager.types.address_list_id.AddressListId"
    """<p>The unique identifier of the address list to retrieve the address from.</p>"""
    address: "capo_mailmanager.types.address.Address"
    """<p>The address to be retrieved from the address list.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetMemberOfAddressListRequest) -> dict:
    out: dict = {}
    out["AddressListId"] = value["address_list_id"]
    out["Address"] = value["address"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetMemberOfAddressListRequest) -> dict:
    out: dict = {}
    out["AddressListId"] = value["address_list_id"]
    out["Address"] = value["address"]
    return out


def _redact_sensitive(value: GetMemberOfAddressListRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "address" in value:
        out["address"] = "*** Sensitive Data Redacted ***"
    return out
