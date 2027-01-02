"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageFeatureResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.total
    import capo_guardduty.types.usage_feature


class UsageFeatureResult(TypedDict, closed=True):
    feature: NotRequired["capo_guardduty.types.usage_feature.UsageFeature"]
    """<p>The feature that generated the usage cost.</p>"""
    total: NotRequired["capo_guardduty.types.total.Total"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageFeatureResult:
    out: UsageFeatureResult = {}  # type: ignore[typeddict-item]
    if data.get("feature") is not None:
        import capo_guardduty.types.usage_feature

        out["feature"] = capo_guardduty.types.usage_feature._deserialize_json(
            data["feature"]
        )
    if data.get("total") is not None:
        import capo_guardduty.types.total

        out["total"] = capo_guardduty.types.total._deserialize_json(data["total"])
    return out
