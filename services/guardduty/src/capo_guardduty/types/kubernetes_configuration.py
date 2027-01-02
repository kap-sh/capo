"""Generated from Smithy shape ``com.amazonaws.guardduty#KubernetesConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.kubernetes_audit_logs_configuration


class KubernetesConfiguration(TypedDict, closed=True):
    audit_logs: NotRequired[
        "capo_guardduty.types.kubernetes_audit_logs_configuration.KubernetesAuditLogsConfiguration"
    ]
    """<p>The status of Kubernetes audit logs as a data source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KubernetesConfiguration) -> dict:
    out: dict = {}
    if "audit_logs" in value:
        import capo_guardduty.types.kubernetes_audit_logs_configuration

        out["auditLogs"] = (
            capo_guardduty.types.kubernetes_audit_logs_configuration._serialize_json(
                value["audit_logs"]
            )
        )
    return out
