"""Generated from Smithy shape ``com.amazonaws.fms#GetProtocolsListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.boolean
    import capo_fms.types.list_id


class GetProtocolsListRequest(TypedDict, closed=True):
    list_id: "capo_fms.types.list_id.ListId"
    """<p>The ID of the Firewall Manager protocols list that you want the details for.</p>"""
    default_list: NotRequired["capo_fms.types.boolean.Boolean"]
    """<p>Specifies whether the list to retrieve is a default list owned by Firewall Manager.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetProtocolsListRequest) -> dict:
    out: dict = {}
    out["ListId"] = value["list_id"]
    if "default_list" in value:
        out["DefaultList"] = value["default_list"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetProtocolsListRequest) -> dict:
    out: dict = {}
    out["ListId"] = value["list_id"]
    if "default_list" in value:
        out["DefaultList"] = value["default_list"]
    return out
