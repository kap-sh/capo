"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateConnectorScanConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.aws_config_connector_arn
    import capo_inspector2.types.connector_scan_configuration


class UpdateConnectorScanConfigurationRequest(TypedDict, closed=True):
    aws_config_connector_arn: (
        "capo_inspector2.types.aws_config_connector_arn.AwsConfigConnectorArn"
    )
    """<p>The ARN of the Amazon Web Services Config connector.</p>"""
    scan_configuration: (
        "capo_inspector2.types.connector_scan_configuration.ConnectorScanConfiguration"
    )
    """<p>The scan configuration settings to apply.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateConnectorScanConfigurationRequest) -> dict:
    out: dict = {}
    out["awsConfigConnectorArn"] = value["aws_config_connector_arn"]
    import capo_inspector2.types.connector_scan_configuration

    out["scanConfiguration"] = (
        capo_inspector2.types.connector_scan_configuration._serialize_json(
            value["scan_configuration"]
        )
    )
    return out
