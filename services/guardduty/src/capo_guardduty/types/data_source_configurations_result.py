"""Generated from Smithy shape ``com.amazonaws.guardduty#DataSourceConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.cloud_trail_configuration_result
    import capo_guardduty.types.dns_logs_configuration_result
    import capo_guardduty.types.flow_logs_configuration_result
    import capo_guardduty.types.kubernetes_configuration_result
    import capo_guardduty.types.malware_protection_configuration_result
    import capo_guardduty.types.s3_logs_configuration_result


class DataSourceConfigurationsResult(TypedDict, closed=True):
    cloud_trail: NotRequired[
        "capo_guardduty.types.cloud_trail_configuration_result.CloudTrailConfigurationResult"
    ]
    """<p>An object that contains information on the status of CloudTrail as a data source.</p>"""
    dns_logs: NotRequired[
        "capo_guardduty.types.dns_logs_configuration_result.DNSLogsConfigurationResult"
    ]
    """<p>An object that contains information on the status of DNS logs as a data source.</p>"""
    flow_logs: NotRequired[
        "capo_guardduty.types.flow_logs_configuration_result.FlowLogsConfigurationResult"
    ]
    """<p>An object that contains information on the status of VPC flow logs as a data source.</p>"""
    s3_logs: NotRequired[
        "capo_guardduty.types.s3_logs_configuration_result.S3LogsConfigurationResult"
    ]
    """<p>An object that contains information on the status of S3 Data event logs as a data source.</p>"""
    kubernetes: NotRequired[
        "capo_guardduty.types.kubernetes_configuration_result.KubernetesConfigurationResult"
    ]
    """<p>An object that contains information on the status of all Kubernetes data sources.</p>"""
    malware_protection: NotRequired[
        "capo_guardduty.types.malware_protection_configuration_result.MalwareProtectionConfigurationResult"
    ]
    """<p>Describes the configuration of Malware Protection data sources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceConfigurationsResult:
    out: DataSourceConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("cloudTrail") is not None:
        import capo_guardduty.types.cloud_trail_configuration_result

        out["cloud_trail"] = (
            capo_guardduty.types.cloud_trail_configuration_result._deserialize_json(
                data["cloudTrail"]
            )
        )
    if data.get("dnsLogs") is not None:
        import capo_guardduty.types.dns_logs_configuration_result

        out["dns_logs"] = (
            capo_guardduty.types.dns_logs_configuration_result._deserialize_json(
                data["dnsLogs"]
            )
        )
    if data.get("flowLogs") is not None:
        import capo_guardduty.types.flow_logs_configuration_result

        out["flow_logs"] = (
            capo_guardduty.types.flow_logs_configuration_result._deserialize_json(
                data["flowLogs"]
            )
        )
    if data.get("s3Logs") is not None:
        import capo_guardduty.types.s3_logs_configuration_result

        out["s3_logs"] = (
            capo_guardduty.types.s3_logs_configuration_result._deserialize_json(
                data["s3Logs"]
            )
        )
    if data.get("kubernetes") is not None:
        import capo_guardduty.types.kubernetes_configuration_result

        out["kubernetes"] = (
            capo_guardduty.types.kubernetes_configuration_result._deserialize_json(
                data["kubernetes"]
            )
        )
    if data.get("malwareProtection") is not None:
        import capo_guardduty.types.malware_protection_configuration_result

        out["malware_protection"] = (
            capo_guardduty.types.malware_protection_configuration_result._deserialize_json(
                data["malwareProtection"]
            )
        )
    return out
