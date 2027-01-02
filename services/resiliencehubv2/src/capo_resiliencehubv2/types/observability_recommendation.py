"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ObservabilityRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.suggested_changes_list


class ObservabilityRecommendation(TypedDict, closed=True):
    suggested_changes: NotRequired[
        "capo_resiliencehubv2.types.suggested_changes_list.SuggestedChangesList"
    ]
    """<p>The list of suggested observability changes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ObservabilityRecommendation:
    out: ObservabilityRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("suggestedChanges") is not None:
        import capo_resiliencehubv2.types.suggested_changes_list

        out["suggested_changes"] = (
            capo_resiliencehubv2.types.suggested_changes_list._deserialize_json(
                data["suggestedChanges"]
            )
        )
    return out
