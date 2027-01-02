"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateStandardsControlAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control_association_updates


class BatchUpdateStandardsControlAssociationsRequest(TypedDict, closed=True):
    standards_control_association_updates: NotRequired[
        "capo_securityhub.types.standards_control_association_updates.StandardsControlAssociationUpdates"
    ]
    """<p> Updates the enablement status of a security control in a specified standard. </p> <p> Calls to this operation return a <code>RESOURCE_NOT_FOUND_EXCEPTION</code> error when the standard subscription for the control has <code>StandardsControlsUpdatable</code> value <code>NOT_READY_FOR_UPDATES</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateStandardsControlAssociationsRequest) -> dict:
    out: dict = {}
    if "standards_control_association_updates" in value:
        import capo_securityhub.types.standards_control_association_updates

        out["StandardsControlAssociationUpdates"] = (
            capo_securityhub.types.standards_control_association_updates._serialize_json(
                value["standards_control_association_updates"]
            )
        )
    return out
