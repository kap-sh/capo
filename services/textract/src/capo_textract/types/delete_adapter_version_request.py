"""Generated from Smithy shape ``com.amazonaws.textract#DeleteAdapterVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_id
    import capo_textract.types.adapter_version


class DeleteAdapterVersionRequest(TypedDict, closed=True):
    adapter_id: "capo_textract.types.adapter_id.AdapterId"
    """<p>A string containing a unique ID for the adapter version that will be deleted.</p>"""
    adapter_version: "capo_textract.types.adapter_version.AdapterVersion"
    """<p>Specifies the adapter version to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteAdapterVersionRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    out["AdapterVersion"] = value["adapter_version"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAdapterVersionRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    out["AdapterVersion"] = value["adapter_version"]
    return out
