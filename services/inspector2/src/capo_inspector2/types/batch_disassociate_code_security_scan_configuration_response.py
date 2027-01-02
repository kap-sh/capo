"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchDisassociateCodeSecurityScanConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.failed_association_result_list
    import capo_inspector2.types.successful_association_result_list


class BatchDisassociateCodeSecurityScanConfigurationResponse(TypedDict, closed=True):
    failed_associations: NotRequired[
        "capo_inspector2.types.failed_association_result_list.FailedAssociationResultList"
    ]
    """<p>Details of any code repositories that failed to be disassociated from the scan configuration.</p>"""
    successful_associations: NotRequired[
        "capo_inspector2.types.successful_association_result_list.SuccessfulAssociationResultList"
    ]
    """<p>Details of code repositories that were successfully disassociated from the scan configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> BatchDisassociateCodeSecurityScanConfigurationResponse:
    out: BatchDisassociateCodeSecurityScanConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("failedAssociations") is not None:
        import capo_inspector2.types.failed_association_result_list

        out["failed_associations"] = (
            capo_inspector2.types.failed_association_result_list._deserialize_json(
                data["failedAssociations"]
            )
        )
    if data.get("successfulAssociations") is not None:
        import capo_inspector2.types.successful_association_result_list

        out["successful_associations"] = (
            capo_inspector2.types.successful_association_result_list._deserialize_json(
                data["successfulAssociations"]
            )
        )
    return out
