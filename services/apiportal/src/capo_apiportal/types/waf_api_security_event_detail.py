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
def serialize_json(value: WafApiSecurityEventDetail) -> dict:
    out: dict = {}
    if "label" in value:
        out["label"] = value["label"]
    if "category" in value:
        out["category"] = value["category"]
    if "confidence" in value:
        import capo_apiportal.types.confidence

        out["confidence"] = capo_apiportal.types.confidence.serialize_json(
            value["confidence"]
        )
    if "web_acl_arn" in value:
        out["webAclArn"] = value["web_acl_arn"]
    return out


def deserialize_json(data: dict) -> WafApiSecurityEventDetail:
    out: WafApiSecurityEventDetail = {}  # type: ignore[typeddict-item]
    if data.get("label") is not None:
        out["label"] = data["label"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    if data.get("confidence") is not None:
        import capo_apiportal.types.confidence

        out["confidence"] = capo_apiportal.types.confidence.deserialize_json(
            data["confidence"]
        )
    if data.get("webAclArn") is not None:
        out["web_acl_arn"] = data["webAclArn"]
    return out
