"""Generated from Smithy shape ``com.amazonaws.omics#UpdateAnnotationStoreVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.creation_time
    import capo_omics.types.description
    import capo_omics.types.resource_id
    import capo_omics.types.store_name
    import capo_omics.types.update_time
    import capo_omics.types.version_name
    import capo_omics.types.version_status


class UpdateAnnotationStoreVersionResponse(TypedDict, closed=True):
    store_id: "capo_omics.types.resource_id.ResourceId"
    """<p> The annotation store ID. </p>"""
    id: "capo_omics.types.resource_id.ResourceId"
    """<p> The annotation store version ID. </p>"""
    status: "capo_omics.types.version_status.VersionStatus"
    """<p> The status of an annotation store version. </p>"""
    name: "capo_omics.types.store_name.StoreName"
    """<p> The name of an annotation store. </p>"""
    version_name: "capo_omics.types.version_name.VersionName"
    """<p> The name of an annotation store version. </p>"""
    description: "capo_omics.types.description.Description"
    """<p> The description of an annotation store version. </p>"""
    creation_time: "capo_omics.types.creation_time.CreationTime"
    """<p> The time stamp for when an annotation store version was created. </p>"""
    update_time: "capo_omics.types.update_time.UpdateTime"
    """<p> The time stamp for when an annotation store version was updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAnnotationStoreVersionResponse:
    out: UpdateAnnotationStoreVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("storeId") is not None:
        out["store_id"] = data["storeId"]
    else:
        out["store_id"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    else:
        out["version_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("creationTime") is not None:
        import capo_omics.types.creation_time

        out["creation_time"] = capo_omics.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("updateTime") is not None:
        import capo_omics.types.update_time

        out["update_time"] = capo_omics.types.update_time._deserialize_json(
            data["updateTime"]
        )
    else:
        import datetime

        out["update_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
