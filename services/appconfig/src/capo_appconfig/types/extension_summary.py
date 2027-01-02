"""Generated from Smithy shape ``com.amazonaws.appconfig#ExtensionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.arn
    import capo_appconfig.types.description
    import capo_appconfig.types.id
    import capo_appconfig.types.integer
    import capo_appconfig.types.name


class ExtensionSummary(TypedDict, closed=True):
    id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The system-generated ID of the extension.</p>"""
    name: NotRequired["capo_appconfig.types.name.Name"]
    """<p>The extension name.</p>"""
    version_number: "capo_appconfig.types.integer.Integer"
    """<p>The extension version number.</p>"""
    arn: NotRequired["capo_appconfig.types.arn.Arn"]
    """<p>The system-generated Amazon Resource Name (ARN) for the extension.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>Information about the extension.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtensionSummary:
    out: ExtensionSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    else:
        out["version_number"] = 0
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
