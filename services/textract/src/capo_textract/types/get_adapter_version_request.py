"""Generated from Smithy shape ``com.amazonaws.textract#GetAdapterVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_id
    import capo_textract.types.adapter_version


class GetAdapterVersionRequest(TypedDict, closed=True):
    adapter_id: "capo_textract.types.adapter_id.AdapterId"
    """<p>A string specifying a unique ID for the adapter version you want to retrieve information for.</p>"""
    adapter_version: "capo_textract.types.adapter_version.AdapterVersion"
    """<p>A string specifying the adapter version you want to retrieve information for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAdapterVersionRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    out["AdapterVersion"] = value["adapter_version"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetAdapterVersionRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    out["AdapterVersion"] = value["adapter_version"]
    return out
