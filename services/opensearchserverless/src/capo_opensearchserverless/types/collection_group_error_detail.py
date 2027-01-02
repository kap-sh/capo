"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionGroupErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_id
    import capo_opensearchserverless.types.collection_group_name


class CollectionGroupErrorDetail(TypedDict, closed=True):
    id: NotRequired[
        "capo_opensearchserverless.types.collection_group_id.CollectionGroupId"
    ]
    """<p>If the request contains collection group IDs, the response includes the IDs provided in the request.</p>"""
    name: NotRequired[
        "capo_opensearchserverless.types.collection_group_name.CollectionGroupName"
    ]
    """<p>If the request contains collection group names, the response includes the names provided in the request.</p>"""
    error_message: NotRequired["str"]
    """<p>A description of the error. For example, <code>The specified Collection Group is not found.</code> </p>"""
    error_code: NotRequired["str"]
    """<p>The error code for the request. For example, <code>NOT_FOUND</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CollectionGroupErrorDetail:
    out: CollectionGroupErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    return out
