"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomPermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.capabilities
    import capo_quicksight.types.custom_permissions_name
    import capo_quicksight.types.governance


class CustomPermissions(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the custom permissions profile.</p>"""
    custom_permissions_name: NotRequired[
        "capo_quicksight.types.custom_permissions_name.CustomPermissionsName"
    ]
    """<p>The name of the custom permissions profile.</p>"""
    capabilities: NotRequired["capo_quicksight.types.capabilities.Capabilities"]
    """<p>A set of actions in the custom permissions profile.</p>"""
    governance: NotRequired["capo_quicksight.types.governance.Governance"]
    """<p>The governance configuration for the custom permissions profile. When you enable governance for a category, Amazon Quick denies access to any current or new capability in that category unless you explicitly set that capability to <code>ALLOW</code> in <code>Capabilities</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomPermissions:
    out: CustomPermissions = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CustomPermissionsName") is not None:
        out["custom_permissions_name"] = data["CustomPermissionsName"]
    if data.get("Capabilities") is not None:
        import capo_quicksight.types.capabilities

        out["capabilities"] = capo_quicksight.types.capabilities._deserialize_json(
            data["Capabilities"]
        )
    if data.get("Governance") is not None:
        import capo_quicksight.types.governance

        out["governance"] = capo_quicksight.types.governance._deserialize_json(
            data["Governance"]
        )
    return out
