"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetStandardsControlAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.standards_control_association_details
    import capo_securityhub.types.unprocessed_standards_control_associations


class BatchGetStandardsControlAssociationsResponse(TypedDict, closed=True):
    standards_control_association_details: NotRequired[
        "capo_securityhub.types.standards_control_association_details.StandardsControlAssociationDetails"
    ]
    """<p>Provides the enablement status of a security control in a specified standard and other details for the control in relation to the specified standard. </p>"""
    unprocessed_associations: NotRequired[
        "capo_securityhub.types.unprocessed_standards_control_associations.UnprocessedStandardsControlAssociations"
    ]
    """<p> A security control (identified with <code>SecurityControlId</code>, <code>SecurityControlArn</code>, or a mix of both parameters) whose enablement status in a specified standard cannot be returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetStandardsControlAssociationsResponse:
    out: BatchGetStandardsControlAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("StandardsControlAssociationDetails") is not None:
        import capo_securityhub.types.standards_control_association_details

        out["standards_control_association_details"] = (
            capo_securityhub.types.standards_control_association_details._deserialize_json(
                data["StandardsControlAssociationDetails"]
            )
        )
    if data.get("UnprocessedAssociations") is not None:
        import capo_securityhub.types.unprocessed_standards_control_associations

        out["unprocessed_associations"] = (
            capo_securityhub.types.unprocessed_standards_control_associations._deserialize_json(
                data["UnprocessedAssociations"]
            )
        )
    return out
