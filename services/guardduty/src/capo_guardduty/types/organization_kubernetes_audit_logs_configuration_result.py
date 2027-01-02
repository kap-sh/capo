"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationKubernetesAuditLogsConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean


class OrganizationKubernetesAuditLogsConfigurationResult(TypedDict, closed=True):
    auto_enable: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Whether Kubernetes audit logs data source should be auto-enabled for new members joining the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationKubernetesAuditLogsConfigurationResult:
    out: OrganizationKubernetesAuditLogsConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("autoEnable") is not None:
        out["auto_enable"] = data["autoEnable"]
    return out
