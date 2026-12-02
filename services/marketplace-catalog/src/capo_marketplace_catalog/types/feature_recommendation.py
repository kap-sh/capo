"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FeatureRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.rationale
    import capo_marketplace_catalog.types.recommendation_severity
    import capo_marketplace_catalog.types.recommended_action
    import capo_marketplace_catalog.types.recommended_feature_id
    import capo_marketplace_catalog.types.recommended_feature_status


class FeatureRecommendation(TypedDict, closed=True):
    feature_id: (
        "capo_marketplace_catalog.types.recommended_feature_id.RecommendedFeatureId"
    )
    """<p>The feature that is recommended. Valid values are <code>REQUEST_PRIVATE_OFFER</code>, <code>REQUEST_A_DEMO</code>, <code>PROMOTIONAL_MEDIA</code>, <code>FREE_TRIAL</code>, and <code>QUICK_LAUNCH</code>.</p>"""
    action: "capo_marketplace_catalog.types.recommended_action.RecommendedAction"
    """<p>What you should do. It might contain a link to the console.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why the feature is recommended.</p>"""
    severity: (
        "capo_marketplace_catalog.types.recommendation_severity.RecommendationSeverity"
    )
    """<p>How much the recommendation blocks the listing. Valid values are <code>BLOCKING</code> and <code>ADVISORY</code>.</p>"""
    status: "capo_marketplace_catalog.types.recommended_feature_status.RecommendedFeatureStatus"
    """<p>Whether the listing has the feature. Valid values are:</p> <ul> <li> <p> <code>PASS</code> - The listing already has the feature.</p> </li> <li> <p> <code>FAIL</code> - The feature is one to turn on.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: FeatureRecommendation) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.recommended_feature_id

    out["FeatureId"] = (
        capo_marketplace_catalog.types.recommended_feature_id.serialize_json(
            value["feature_id"]
        )
    )
    out["Action"] = value["action"]
    out["Rationale"] = value["rationale"]
    import capo_marketplace_catalog.types.recommendation_severity

    out["Severity"] = (
        capo_marketplace_catalog.types.recommendation_severity.serialize_json(
            value["severity"]
        )
    )
    import capo_marketplace_catalog.types.recommended_feature_status

    out["Status"] = (
        capo_marketplace_catalog.types.recommended_feature_status.serialize_json(
            value["status"]
        )
    )
    return out


def deserialize_json(data: dict) -> FeatureRecommendation:
    out: FeatureRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("FeatureId") is not None:
        import capo_marketplace_catalog.types.recommended_feature_id

        out["feature_id"] = (
            capo_marketplace_catalog.types.recommended_feature_id.deserialize_json(
                data["FeatureId"]
            )
        )
    else:
        import typing

        out["feature_id"] = typing.cast(
            "capo_marketplace_catalog.types.recommended_feature_id.RecommendedFeatureId",
            "",
        )
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    else:
        out["action"] = ""
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    if data.get("Severity") is not None:
        import capo_marketplace_catalog.types.recommendation_severity

        out["severity"] = (
            capo_marketplace_catalog.types.recommendation_severity.deserialize_json(
                data["Severity"]
            )
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_marketplace_catalog.types.recommendation_severity.RecommendationSeverity",
            "",
        )
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.recommended_feature_status

        out["status"] = (
            capo_marketplace_catalog.types.recommended_feature_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_marketplace_catalog.types.recommended_feature_status.RecommendedFeatureStatus",
            "",
        )
    return out
