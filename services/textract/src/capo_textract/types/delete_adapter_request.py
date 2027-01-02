"""Generated from Smithy shape ``com.amazonaws.textract#DeleteAdapterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_id


class DeleteAdapterRequest(TypedDict, closed=True):
    adapter_id: "capo_textract.types.adapter_id.AdapterId"
    """<p>A string containing a unique ID for the adapter to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    return out
