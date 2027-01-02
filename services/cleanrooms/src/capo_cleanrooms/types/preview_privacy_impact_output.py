"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PreviewPrivacyImpactOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.privacy_impact


class PreviewPrivacyImpactOutput(TypedDict, closed=True):
    privacy_impact: "capo_cleanrooms.types.privacy_impact.PrivacyImpact"
    """<p>An estimate of the number of aggregation functions that the member who can query can run given the epsilon and noise parameters. This does not change the privacy budget.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PreviewPrivacyImpactOutput:
    out: PreviewPrivacyImpactOutput = {}  # type: ignore[typeddict-item]
    if data.get("privacyImpact") is not None:
        import capo_cleanrooms.types.privacy_impact

        out["privacy_impact"] = capo_cleanrooms.types.privacy_impact._deserialize_json(
            data["privacyImpact"]
        )
    else:
        out["privacy_impact"] = {"$unknown": {"name": ""}}
    return out
