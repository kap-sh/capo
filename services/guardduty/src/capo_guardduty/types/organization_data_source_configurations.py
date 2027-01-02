"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationDataSourceConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_kubernetes_configuration
    import capo_guardduty.types.organization_malware_protection_configuration
    import capo_guardduty.types.organization_s3_logs_configuration


class OrganizationDataSourceConfigurations(TypedDict, closed=True):
    s3_logs: NotRequired[
        "capo_guardduty.types.organization_s3_logs_configuration.OrganizationS3LogsConfiguration"
    ]
    """<p>Describes whether S3 data event logs are enabled for new members of the organization.</p>"""
    kubernetes: NotRequired[
        "capo_guardduty.types.organization_kubernetes_configuration.OrganizationKubernetesConfiguration"
    ]
    """<p>Describes the configuration of Kubernetes data sources for new members of the organization.</p>"""
    malware_protection: NotRequired[
        "capo_guardduty.types.organization_malware_protection_configuration.OrganizationMalwareProtectionConfiguration"
    ]
    """<p>Describes the configuration of Malware Protection for new members of the organization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationDataSourceConfigurations) -> dict:
    out: dict = {}
    if "s3_logs" in value:
        import capo_guardduty.types.organization_s3_logs_configuration

        out["s3Logs"] = (
            capo_guardduty.types.organization_s3_logs_configuration._serialize_json(
                value["s3_logs"]
            )
        )
    if "kubernetes" in value:
        import capo_guardduty.types.organization_kubernetes_configuration

        out["kubernetes"] = (
            capo_guardduty.types.organization_kubernetes_configuration._serialize_json(
                value["kubernetes"]
            )
        )
    if "malware_protection" in value:
        import capo_guardduty.types.organization_malware_protection_configuration

        out["malwareProtection"] = (
            capo_guardduty.types.organization_malware_protection_configuration._serialize_json(
                value["malware_protection"]
            )
        )
    return out
