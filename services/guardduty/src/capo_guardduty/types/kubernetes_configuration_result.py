"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.kubernetes_audit_logs_configuration_result


class KubernetesConfigurationResult(TypedDict, closed=True):
    audit_logs: NotRequired[
        "capo_guardduty.types.kubernetes_audit_logs_configuration_result.KubernetesAuditLogsConfigurationResult"
    ]
    """<p>Describes whether Kubernetes audit logs are enabled as a data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesConfigurationResult:
    out: KubernetesConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("auditLogs") is not None:
        import capo_guardduty.types.kubernetes_audit_logs_configuration_result

        out["audit_logs"] = (
            capo_guardduty.types.kubernetes_audit_logs_configuration_result._deserialize_json(
                data["auditLogs"]
            )
        )
    return out
