"""Generated from Smithy shape ``com.amazonaws.inspector2#FailedAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.association_result_status_code
    import capo_inspector2.types.association_result_status_message
    import capo_inspector2.types.code_security_resource
    import capo_inspector2.types.scan_configuration_arn


class FailedAssociationResult(TypedDict, closed=True):
    scan_configuration_arn: NotRequired[
        "capo_inspector2.types.scan_configuration_arn.ScanConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the scan configuration that failed to be associated or disassociated.</p>"""
    resource: NotRequired[
        "capo_inspector2.types.code_security_resource.CodeSecurityResource"
    ]
    status_code: NotRequired[
        "capo_inspector2.types.association_result_status_code.AssociationResultStatusCode"
    ]
    """<p>The status code indicating why the association or disassociation failed.</p>"""
    status_message: NotRequired[
        "capo_inspector2.types.association_result_status_message.AssociationResultStatusMessage"
    ]
    """<p>A message explaining why the association or disassociation failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailedAssociationResult:
    out: FailedAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("scanConfigurationArn") is not None:
        out["scan_configuration_arn"] = data["scanConfigurationArn"]
    if data.get("resource") is not None:
        import capo_inspector2.types.code_security_resource

        out["resource"] = (
            capo_inspector2.types.code_security_resource._deserialize_json(
                data["resource"]
            )
        )
    if data.get("statusCode") is not None:
        import capo_inspector2.types.association_result_status_code

        out["status_code"] = (
            capo_inspector2.types.association_result_status_code._deserialize_json(
                data["statusCode"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    return out
