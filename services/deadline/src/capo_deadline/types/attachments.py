"""Generated from Smithy shape ``com.amazonaws.deadline#Attachments``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.job_attachments_file_system
    import capo_deadline.types.manifest_properties_list


class Attachments(TypedDict, closed=True):
    manifests: "capo_deadline.types.manifest_properties_list.ManifestPropertiesList"
    """The manifest properties for the attachments."""
    file_system: (
        "capo_deadline.types.job_attachments_file_system.JobAttachmentsFileSystem"
    )
    """The file system location for the attachments."""


# --- restJson1 ser/de ---
def _serialize_json(value: Attachments) -> dict:
    out: dict = {}
    import capo_deadline.types.manifest_properties_list

    out["manifests"] = capo_deadline.types.manifest_properties_list._serialize_json(
        value["manifests"]
    )
    import capo_deadline.types.job_attachments_file_system

    out["fileSystem"] = capo_deadline.types.job_attachments_file_system._serialize_json(
        value.get("file_system", "COPIED")
    )
    return out


def _deserialize_json(data: dict) -> Attachments:
    out: Attachments = {}  # type: ignore[typeddict-item]
    if data.get("manifests") is not None:
        import capo_deadline.types.manifest_properties_list

        out["manifests"] = (
            capo_deadline.types.manifest_properties_list._deserialize_json(
                data["manifests"]
            )
        )
    else:
        out["manifests"] = []
    if data.get("fileSystem") is not None:
        import capo_deadline.types.job_attachments_file_system

        out["file_system"] = (
            capo_deadline.types.job_attachments_file_system._deserialize_json(
                data["fileSystem"]
            )
        )
    else:
        out["file_system"] = "COPIED"
    return out


def _redact_sensitive(value: Attachments) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "manifests" in value:
        import capo_deadline.types.manifest_properties_list

        out["manifests"] = (
            capo_deadline.types.manifest_properties_list._redact_sensitive(
                value["manifests"]
            )
        )
    return out
