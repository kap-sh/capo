"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchUpdateStandardsControlAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_standards_control_association_updates


class BatchUpdateStandardsControlAssociationsResponse(TypedDict, closed=True):
    unprocessed_association_updates: NotRequired[
        "capo_securityhub.types.unprocessed_standards_control_association_updates.UnprocessedStandardsControlAssociationUpdates"
    ]
    """<p> A security control (identified with <code>SecurityControlId</code>, <code>SecurityControlArn</code>, or a mix of both parameters) whose enablement status in a specified standard couldn't be updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateStandardsControlAssociationsResponse:
    out: BatchUpdateStandardsControlAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UnprocessedAssociationUpdates") is not None:
        import capo_securityhub.types.unprocessed_standards_control_association_updates

        out["unprocessed_association_updates"] = (
            capo_securityhub.types.unprocessed_standards_control_association_updates._deserialize_json(
                data["UnprocessedAssociationUpdates"]
            )
        )
    return out
