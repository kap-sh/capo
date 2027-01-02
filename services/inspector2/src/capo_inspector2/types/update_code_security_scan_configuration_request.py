"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateCodeSecurityScanConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_scan_configuration
    import capo_inspector2.types.scan_configuration_arn


class UpdateCodeSecurityScanConfigurationRequest(TypedDict, closed=True):
    scan_configuration_arn: (
        "capo_inspector2.types.scan_configuration_arn.ScanConfigurationArn"
    )
    """<p>The Amazon Resource Name (ARN) of the scan configuration to update.</p>"""
    configuration: "capo_inspector2.types.code_security_scan_configuration.CodeSecurityScanConfiguration"
    """<p>The updated configuration settings for the code security scan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCodeSecurityScanConfigurationRequest) -> dict:
    out: dict = {}
    out["scanConfigurationArn"] = value["scan_configuration_arn"]
    import capo_inspector2.types.code_security_scan_configuration

    out["configuration"] = (
        capo_inspector2.types.code_security_scan_configuration._serialize_json(
            value["configuration"]
        )
    )
    return out
