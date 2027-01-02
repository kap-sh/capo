"""Generated from Smithy shape ``com.amazonaws.securityhub#Threat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.file_path_list
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class Threat(TypedDict, closed=True):
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the threat. </p> <p>Length Constraints: Minimum of 1 length. Maximum of 128 length.</p>"""
    severity: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The severity of the threat. </p> <p>Length Constraints: Minimum of 1 length. Maximum of 128 length.</p>"""
    item_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>This total number of items in which the threat has been detected. </p>"""
    file_paths: NotRequired["capo_securityhub.types.file_path_list.FilePathList"]
    """<p>Provides information about the file paths that were affected by the threat. </p> <p>Array Members: Minimum number of 1 item. Maximum number of 5 items.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Threat) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "severity" in value:
        out["Severity"] = value["severity"]
    if "item_count" in value:
        out["ItemCount"] = value["item_count"]
    if "file_paths" in value:
        import capo_securityhub.types.file_path_list

        out["FilePaths"] = capo_securityhub.types.file_path_list._serialize_json(
            value["file_paths"]
        )
    return out


def _deserialize_json(data: dict) -> Threat:
    out: Threat = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Severity") is not None:
        out["severity"] = data["Severity"]
    if data.get("ItemCount") is not None:
        out["item_count"] = data["ItemCount"]
    if data.get("FilePaths") is not None:
        import capo_securityhub.types.file_path_list

        out["file_paths"] = capo_securityhub.types.file_path_list._deserialize_json(
            data["FilePaths"]
        )
    return out
