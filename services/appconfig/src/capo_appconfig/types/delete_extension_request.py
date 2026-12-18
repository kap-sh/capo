"""Generated from Smithy shape ``com.amazonaws.appconfig#DeleteExtensionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.identifier
    import capo_appconfig.types.integer


class DeleteExtensionRequest(TypedDict, closed=True):
    extension_identifier: "capo_appconfig.types.identifier.Identifier"
    """<p>The name, ID, or Amazon Resource Name (ARN) of the extension you want to delete.</p>"""
    version_number: NotRequired["capo_appconfig.types.integer.Integer"]
    """<p>A specific version of an extension to delete. If omitted, the highest version is deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteExtensionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteExtensionRequest:
    out: DeleteExtensionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ExtensionIdentifier") is not None:
        out["extension_identifier"] = data["ExtensionIdentifier"]
    else:
        out["extension_identifier"] = ""
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    return out
