"""Generated from Smithy shape ``com.amazonaws.textract#UpdateAdapterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_description
    import capo_textract.types.adapter_id
    import capo_textract.types.adapter_name
    import capo_textract.types.auto_update


class UpdateAdapterRequest(TypedDict, closed=True):
    adapter_id: "capo_textract.types.adapter_id.AdapterId"
    """<p>A string containing a unique ID for the adapter that will be updated.</p>"""
    description: NotRequired[
        "capo_textract.types.adapter_description.AdapterDescription"
    ]
    """<p>The new description to be applied to the adapter.</p>"""
    adapter_name: NotRequired["capo_textract.types.adapter_name.AdapterName"]
    """<p>The new name to be applied to the adapter.</p>"""
    auto_update: NotRequired["capo_textract.types.auto_update.AutoUpdate"]
    """<p>The new auto-update status to be applied to the adapter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    if "description" in value:
        out["Description"] = value["description"]
    if "adapter_name" in value:
        out["AdapterName"] = value["adapter_name"]
    if "auto_update" in value:
        import capo_textract.types.auto_update

        out["AutoUpdate"] = capo_textract.types.auto_update._serialize_aws_json_1_1(
            value["auto_update"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterId"] = value["adapter_id"]
    if "description" in value:
        out["Description"] = value["description"]
    if "adapter_name" in value:
        out["AdapterName"] = value["adapter_name"]
    if "auto_update" in value:
        import capo_textract.types.auto_update

        out["AutoUpdate"] = capo_textract.types.auto_update._serialize_cbor(
            value["auto_update"]
        )
    return out
