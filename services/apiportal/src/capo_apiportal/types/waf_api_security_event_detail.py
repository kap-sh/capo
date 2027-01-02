"""Generated from Smithy shape ``com.amazonaws.apiportal#WafApiSecurityEventDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.confidence
    import capo_apiportal.types.threat_category
    import capo_apiportal.types.threat_label
    import capo_apiportal.types.web_acl_arn


class WafApiSecurityEventDetail(TypedDict, closed=True):
    label: NotRequired["capo_apiportal.types.threat_label.ThreatLabel"]
    """Detection label (attack type + confidence tier)."""
    category: NotRequired["capo_apiportal.types.threat_category.ThreatCategory"]
    """OWASP class — the primary display value (e.g. "API2:2023")."""
    confidence: NotRequired["capo_apiportal.types.confidence.Confidence"]
    """Confidence tier of the detection."""
    web_acl_arn: NotRequired["capo_apiportal.types.web_acl_arn.WebAclArn"]
    """WebACL that produced the event."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WafApiSecurityEventDetail:
    out: WafApiSecurityEventDetail = {}  # type: ignore[typeddict-item]
    if data.get("label") is not None:
        out["label"] = data["label"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    if data.get("confidence") is not None:
        import capo_apiportal.types.confidence

        out["confidence"] = capo_apiportal.types.confidence._deserialize_json(
            data["confidence"]
        )
    if data.get("webAclArn") is not None:
        out["web_acl_arn"] = data["webAclArn"]
    return out
