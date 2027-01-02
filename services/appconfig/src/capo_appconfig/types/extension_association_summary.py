"""Generated from Smithy shape ``com.amazonaws.appconfig#ExtensionAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.arn
    import capo_appconfig.types.identifier


class ExtensionAssociationSummary(TypedDict, closed=True):
    id: NotRequired["capo_appconfig.types.identifier.Identifier"]
    """<p>The extension association ID. This ID is used to call other <code>ExtensionAssociation</code> API actions such as <code>GetExtensionAssociation</code> or <code>DeleteExtensionAssociation</code>.</p>"""
    extension_arn: NotRequired["capo_appconfig.types.arn.Arn"]
    """<p>The system-generated Amazon Resource Name (ARN) for the extension.</p>"""
    resource_arn: NotRequired["capo_appconfig.types.arn.Arn"]
    """<p>The ARNs of applications, configuration profiles, or environments defined in the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtensionAssociationSummary:
    out: ExtensionAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ExtensionArn") is not None:
        out["extension_arn"] = data["ExtensionArn"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
