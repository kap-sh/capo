"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationKubernetesConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.organization_kubernetes_audit_logs_configuration_result


class OrganizationKubernetesConfigurationResult(TypedDict, closed=True):
    audit_logs: NotRequired[
        "capo_guardduty.types.organization_kubernetes_audit_logs_configuration_result.OrganizationKubernetesAuditLogsConfigurationResult"
    ]
    """<p>The current configuration of Kubernetes audit logs as a data source for the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationKubernetesConfigurationResult:
    out: OrganizationKubernetesConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("auditLogs") is not None:
        import capo_guardduty.types.organization_kubernetes_audit_logs_configuration_result

        out["audit_logs"] = (
            capo_guardduty.types.organization_kubernetes_audit_logs_configuration_result._deserialize_json(
                data["auditLogs"]
            )
        )
    return out
