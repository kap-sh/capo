"""Generated from Smithy shape ``com.amazonaws.devopsguru#ReactiveOrganizationInsights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.reactive_organization_insight_summary

ReactiveOrganizationInsights: TypeAlias = list[
    "capo_devops_guru.types.reactive_organization_insight_summary.ReactiveOrganizationInsightSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReactiveOrganizationInsights:
    import capo_devops_guru.types.reactive_organization_insight_summary

    out: ReactiveOrganizationInsights = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.reactive_organization_insight_summary._deserialize_json(
                item
            )
        )
    return out
