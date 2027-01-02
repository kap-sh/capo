"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#Recommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class Recommendation(TypedDict, closed=True):
    recommendation_text: NotRequired[
        "capo_route53_recovery_readiness.types.__string.__string"
    ]
    """<p>Text of the recommendations that are provided to make an application more recovery resilient.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("recommendationText") is not None:
        out["recommendation_text"] = data["recommendationText"]
    return out
