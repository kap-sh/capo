"""Generated from Smithy shape ``com.amazonaws.devopsguru#ProactiveOrganizationInsights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.proactive_organization_insight_summary

ProactiveOrganizationInsights: TypeAlias = list[
    "capo_devops_guru.types.proactive_organization_insight_summary.ProactiveOrganizationInsightSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProactiveOrganizationInsights:
    import capo_devops_guru.types.proactive_organization_insight_summary

    out: ProactiveOrganizationInsights = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.proactive_organization_insight_summary._deserialize_json(
                item
            )
        )
    return out
