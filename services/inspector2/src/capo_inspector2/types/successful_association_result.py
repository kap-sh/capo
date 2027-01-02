"""Generated from Smithy shape ``com.amazonaws.inspector2#SuccessfulAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_resource
    import capo_inspector2.types.scan_configuration_arn


class SuccessfulAssociationResult(TypedDict, closed=True):
    scan_configuration_arn: NotRequired[
        "capo_inspector2.types.scan_configuration_arn.ScanConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the scan configuration that was successfully associated or disassociated.</p>"""
    resource: NotRequired[
        "capo_inspector2.types.code_security_resource.CodeSecurityResource"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulAssociationResult:
    out: SuccessfulAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("scanConfigurationArn") is not None:
        out["scan_configuration_arn"] = data["scanConfigurationArn"]
    if data.get("resource") is not None:
        import capo_inspector2.types.code_security_resource

        out["resource"] = (
            capo_inspector2.types.code_security_resource._deserialize_json(
                data["resource"]
            )
        )
    return out
