"""Generated from Smithy shape ``com.amazonaws.networkfirewall#UpdateLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.enable_monitoring_dashboard
    import capo_network_firewall.types.logging_configuration
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.resource_name


class UpdateLoggingConfigurationResponse(TypedDict, closed=True):
    firewall_arn: NotRequired["capo_network_firewall.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the firewall.</p>"""
    firewall_name: NotRequired["capo_network_firewall.types.resource_name.ResourceName"]
    """<p>The descriptive name of the firewall. You can't change the name of a firewall after you create it.</p>"""
    logging_configuration: NotRequired[
        "capo_network_firewall.types.logging_configuration.LoggingConfiguration"
    ]
    enable_monitoring_dashboard: NotRequired[
        "capo_network_firewall.types.enable_monitoring_dashboard.EnableMonitoringDashboard"
    ]
    """<p>A boolean that reflects whether or not the firewall monitoring dashboard is enabled on a firewall.</p> <p> Returns <code>TRUE</code> when the firewall monitoring dashboard is enabled on the firewall. Returns <code>FALSE</code> when the firewall monitoring dashboard is not enabled on the firewall. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateLoggingConfigurationResponse:
    out: UpdateLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallArn") is not None:
        out["firewall_arn"] = data["FirewallArn"]
    if data.get("FirewallName") is not None:
        out["firewall_name"] = data["FirewallName"]
    if data.get("LoggingConfiguration") is not None:
        import capo_network_firewall.types.logging_configuration

        out["logging_configuration"] = (
            capo_network_firewall.types.logging_configuration._deserialize_aws_json_1_0(
                data["LoggingConfiguration"]
            )
        )
    if data.get("EnableMonitoringDashboard") is not None:
        out["enable_monitoring_dashboard"] = data["EnableMonitoringDashboard"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateLoggingConfigurationResponse:
    out: UpdateLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallArn") is not None:
        out["firewall_arn"] = data["FirewallArn"]
    if data.get("FirewallName") is not None:
        out["firewall_name"] = data["FirewallName"]
    if data.get("LoggingConfiguration") is not None:
        import capo_network_firewall.types.logging_configuration

        out["logging_configuration"] = (
            capo_network_firewall.types.logging_configuration._deserialize_cbor(
                data["LoggingConfiguration"]
            )
        )
    if data.get("EnableMonitoringDashboard") is not None:
        out["enable_monitoring_dashboard"] = data["EnableMonitoringDashboard"]
    return out
