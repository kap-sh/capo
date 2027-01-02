"""Generated from Smithy shape ``com.amazonaws.workdocs#FolderMetadata``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.hash_type
    import capo_workdocs.types.id_type
    import capo_workdocs.types.resource_id_type
    import capo_workdocs.types.resource_name_type
    import capo_workdocs.types.resource_state_type
    import capo_workdocs.types.shared_labels
    import capo_workdocs.types.size_type
    import capo_workdocs.types.timestamp_type


class FolderMetadata(TypedDict, closed=True):
    id: NotRequired["capo_workdocs.types.resource_id_type.ResourceIdType"]
    """<p>The ID of the folder.</p>"""
    name: NotRequired["capo_workdocs.types.resource_name_type.ResourceNameType"]
    """<p>The name of the folder.</p>"""
    creator_id: NotRequired["capo_workdocs.types.id_type.IdType"]
    """<p>The ID of the creator.</p>"""
    parent_folder_id: NotRequired["capo_workdocs.types.resource_id_type.ResourceIdType"]
    """<p>The ID of the parent folder.</p>"""
    created_timestamp: NotRequired["capo_workdocs.types.timestamp_type.TimestampType"]
    """<p>The time when the folder was created.</p>"""
    modified_timestamp: NotRequired["capo_workdocs.types.timestamp_type.TimestampType"]
    """<p>The time when the folder was updated.</p>"""
    resource_state: NotRequired[
        "capo_workdocs.types.resource_state_type.ResourceStateType"
    ]
    """<p>The resource state of the folder.</p>"""
    signature: NotRequired["capo_workdocs.types.hash_type.HashType"]
    """<p>The unique identifier created from the subfolders and documents of the folder.</p>"""
    labels: NotRequired["capo_workdocs.types.shared_labels.SharedLabels"]
    """<p>List of labels on the folder.</p>"""
    size: NotRequired["capo_workdocs.types.size_type.SizeType"]
    """<p>The size of the folder metadata.</p>"""
    latest_version_size: NotRequired["capo_workdocs.types.size_type.SizeType"]
    """<p>The size of the latest version of the folder metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FolderMetadata:
    out: FolderMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatorId") is not None:
        out["creator_id"] = data["CreatorId"]
    if data.get("ParentFolderId") is not None:
        out["parent_folder_id"] = data["ParentFolderId"]
    if data.get("CreatedTimestamp") is not None:
        import capo_workdocs.types.timestamp_type

        out["created_timestamp"] = capo_workdocs.types.timestamp_type._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("ModifiedTimestamp") is not None:
        import capo_workdocs.types.timestamp_type

        out["modified_timestamp"] = (
            capo_workdocs.types.timestamp_type._deserialize_json(
                data["ModifiedTimestamp"]
            )
        )
    if data.get("ResourceState") is not None:
        import capo_workdocs.types.resource_state_type

        out["resource_state"] = (
            capo_workdocs.types.resource_state_type._deserialize_json(
                data["ResourceState"]
            )
        )
    if data.get("Signature") is not None:
        out["signature"] = data["Signature"]
    if data.get("Labels") is not None:
        import capo_workdocs.types.shared_labels

        out["labels"] = capo_workdocs.types.shared_labels._deserialize_json(
            data["Labels"]
        )
    if data.get("Size") is not None:
        out["size"] = data["Size"]
    if data.get("LatestVersionSize") is not None:
        out["latest_version_size"] = data["LatestVersionSize"]
    return out


def _redact_sensitive(value: FolderMetadata) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
