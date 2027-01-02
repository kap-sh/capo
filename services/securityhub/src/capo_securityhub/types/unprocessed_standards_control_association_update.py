"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedStandardsControlAssociationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.standards_control_association_update
    import capo_securityhub.types.unprocessed_error_code


class UnprocessedStandardsControlAssociationUpdate(TypedDict, closed=True):
    standards_control_association_update: NotRequired[
        "capo_securityhub.types.standards_control_association_update.StandardsControlAssociationUpdate"
    ]
    """<p>An array of control and standard associations for which an update failed when calling <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateStandardsControlAssociations.html">BatchUpdateStandardsControlAssociations</a>. </p>"""
    error_code: NotRequired[
        "capo_securityhub.types.unprocessed_error_code.UnprocessedErrorCode"
    ]
    """<p>The error code for the unprocessed update of the control's enablement status in the specified standard. The <code>NOT_FOUND</code> value has been deprecated and replaced by the <code>RESOURCE_NOT_FOUND</code> value.</p>"""
    error_reason: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The reason why a control's enablement status in the specified standard couldn't be updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedStandardsControlAssociationUpdate:
    out: UnprocessedStandardsControlAssociationUpdate = {}  # type: ignore[typeddict-item]
    if data.get("StandardsControlAssociationUpdate") is not None:
        import capo_securityhub.types.standards_control_association_update

        out["standards_control_association_update"] = (
            capo_securityhub.types.standards_control_association_update._deserialize_json(
                data["StandardsControlAssociationUpdate"]
            )
        )
    if data.get("ErrorCode") is not None:
        import capo_securityhub.types.unprocessed_error_code

        out["error_code"] = (
            capo_securityhub.types.unprocessed_error_code._deserialize_json(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorReason") is not None:
        out["error_reason"] = data["ErrorReason"]
    return out
