"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationDataSourceConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_kubernetes_configuration_result
    import capo_guardduty.types.organization_malware_protection_configuration_result
    import capo_guardduty.types.organization_s3_logs_configuration_result


class OrganizationDataSourceConfigurationsResult(TypedDict, closed=True):
    s3_logs: NotRequired[
        "capo_guardduty.types.organization_s3_logs_configuration_result.OrganizationS3LogsConfigurationResult"
    ]
    """<p>Describes whether S3 data event logs are enabled as a data source.</p>"""
    kubernetes: NotRequired[
        "capo_guardduty.types.organization_kubernetes_configuration_result.OrganizationKubernetesConfigurationResult"
    ]
    """<p>Describes the configuration of Kubernetes data sources.</p>"""
    malware_protection: NotRequired[
        "capo_guardduty.types.organization_malware_protection_configuration_result.OrganizationMalwareProtectionConfigurationResult"
    ]
    """<p>Describes the configuration of Malware Protection data source for an organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationDataSourceConfigurationsResult:
    out: OrganizationDataSourceConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("s3Logs") is not None:
        import capo_guardduty.types.organization_s3_logs_configuration_result

        out["s3_logs"] = (
            capo_guardduty.types.organization_s3_logs_configuration_result._deserialize_json(
                data["s3Logs"]
            )
        )
    if data.get("kubernetes") is not None:
        import capo_guardduty.types.organization_kubernetes_configuration_result

        out["kubernetes"] = (
            capo_guardduty.types.organization_kubernetes_configuration_result._deserialize_json(
                data["kubernetes"]
            )
        )
    if data.get("malwareProtection") is not None:
        import capo_guardduty.types.organization_malware_protection_configuration_result

        out["malware_protection"] = (
            capo_guardduty.types.organization_malware_protection_configuration_result._deserialize_json(
                data["malwareProtection"]
            )
        )
    return out
