"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlDomainInsightsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.control_domain_insights

ControlDomainInsightsList: TypeAlias = list[
    "capo_auditmanager.types.control_domain_insights.ControlDomainInsights"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlDomainInsightsList:
    import capo_auditmanager.types.control_domain_insights

    out: ControlDomainInsightsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.control_domain_insights._deserialize_json(item)
        )
    return out
