"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceInsightHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.num_open_proactive_insights
    import capo_devops_guru.types.num_open_reactive_insights


class ServiceInsightHealth(TypedDict, closed=True):
    open_proactive_insights: (
        "capo_devops_guru.types.num_open_proactive_insights.NumOpenProactiveInsights"
    )
    """<p>The number of open proactive insights in the Amazon Web Services service</p>"""
    open_reactive_insights: (
        "capo_devops_guru.types.num_open_reactive_insights.NumOpenReactiveInsights"
    )
    """<p>The number of open reactive insights in the Amazon Web Services service</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceInsightHealth:
    out: ServiceInsightHealth = {}  # type: ignore[typeddict-item]
    if data.get("OpenProactiveInsights") is not None:
        out["open_proactive_insights"] = data["OpenProactiveInsights"]
    else:
        out["open_proactive_insights"] = 0
    if data.get("OpenReactiveInsights") is not None:
        out["open_reactive_insights"] = data["OpenReactiveInsights"]
    else:
        out["open_reactive_insights"] = 0
    return out
