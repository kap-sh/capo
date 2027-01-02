"""Generated from Smithy shape ``com.amazonaws.devopsguru#ProactiveInsights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.proactive_insight_summary

ProactiveInsights: TypeAlias = list[
    "capo_devops_guru.types.proactive_insight_summary.ProactiveInsightSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProactiveInsights:
    import capo_devops_guru.types.proactive_insight_summary

    out: ProactiveInsights = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.proactive_insight_summary._deserialize_json(item)
        )
    return out
