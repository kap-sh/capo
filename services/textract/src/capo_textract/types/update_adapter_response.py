"""Generated from Smithy shape ``com.amazonaws.textract#UpdateAdapterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_description
    import capo_textract.types.adapter_id
    import capo_textract.types.adapter_name
    import capo_textract.types.auto_update
    import capo_textract.types.date_time
    import capo_textract.types.feature_types


class UpdateAdapterResponse(TypedDict, closed=True):
    adapter_id: NotRequired["capo_textract.types.adapter_id.AdapterId"]
    """<p>A string containing a unique ID for the adapter that has been updated.</p>"""
    adapter_name: NotRequired["capo_textract.types.adapter_name.AdapterName"]
    """<p>A string containing the name of the adapter that has been updated.</p>"""
    creation_time: NotRequired["capo_textract.types.date_time.DateTime"]
    """<p>An object specifying the creation time of the the adapter that has been updated.</p>"""
    description: NotRequired[
        "capo_textract.types.adapter_description.AdapterDescription"
    ]
    """<p>A string containing the description of the adapter that has been updated.</p>"""
    feature_types: NotRequired["capo_textract.types.feature_types.FeatureTypes"]
    """<p>List of the targeted feature types for the updated adapter.</p>"""
    auto_update: NotRequired["capo_textract.types.auto_update.AutoUpdate"]
    """<p>The auto-update status of the adapter that has been updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateAdapterResponse:
    out: UpdateAdapterResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdapterId") is not None:
        out["adapter_id"] = data["AdapterId"]
    if data.get("AdapterName") is not None:
        out["adapter_name"] = data["AdapterName"]
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("FeatureTypes") is not None:
        import capo_textract.types.feature_types

        out["feature_types"] = (
            capo_textract.types.feature_types._deserialize_aws_json_1_1(
                data["FeatureTypes"]
            )
        )
    if data.get("AutoUpdate") is not None:
        import capo_textract.types.auto_update

        out["auto_update"] = capo_textract.types.auto_update._deserialize_aws_json_1_1(
            data["AutoUpdate"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateAdapterResponse:
    out: UpdateAdapterResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdapterId") is not None:
        out["adapter_id"] = data["AdapterId"]
    if data.get("AdapterName") is not None:
        out["adapter_name"] = data["AdapterName"]
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("FeatureTypes") is not None:
        import capo_textract.types.feature_types

        out["feature_types"] = capo_textract.types.feature_types._deserialize_cbor(
            data["FeatureTypes"]
        )
    if data.get("AutoUpdate") is not None:
        import capo_textract.types.auto_update

        out["auto_update"] = capo_textract.types.auto_update._deserialize_cbor(
            data["AutoUpdate"]
        )
    return out
