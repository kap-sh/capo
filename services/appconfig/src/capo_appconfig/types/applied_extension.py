"""Generated from Smithy shape ``com.amazonaws.appconfig#AppliedExtension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.id
    import capo_appconfig.types.integer
    import capo_appconfig.types.parameter_value_map


class AppliedExtension(TypedDict, closed=True):
    extension_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The system-generated ID of the extension.</p>"""
    extension_association_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The system-generated ID for the association.</p>"""
    version_number: "capo_appconfig.types.integer.Integer"
    """<p>The extension version number.</p>"""
    parameters: NotRequired[
        "capo_appconfig.types.parameter_value_map.ParameterValueMap"
    ]
    """<p>One or more parameters for the actions called by the extension.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppliedExtension:
    out: AppliedExtension = {}  # type: ignore[typeddict-item]
    if data.get("ExtensionId") is not None:
        out["extension_id"] = data["ExtensionId"]
    if data.get("ExtensionAssociationId") is not None:
        out["extension_association_id"] = data["ExtensionAssociationId"]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    else:
        out["version_number"] = 0
    if data.get("Parameters") is not None:
        import capo_appconfig.types.parameter_value_map

        out["parameters"] = capo_appconfig.types.parameter_value_map._deserialize_json(
            data["Parameters"]
        )
    return out
