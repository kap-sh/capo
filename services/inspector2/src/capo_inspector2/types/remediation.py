"""Generated from Smithy shape ``com.amazonaws.inspector2#Remediation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.recommendation


class Remediation(TypedDict, closed=True):
    recommendation: NotRequired["capo_inspector2.types.recommendation.Recommendation"]
    """<p>An object that contains information about the recommended course of action to remediate the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Remediation:
    out: Remediation = {}  # type: ignore[typeddict-item]
    if data.get("recommendation") is not None:
        import capo_inspector2.types.recommendation

        out["recommendation"] = capo_inspector2.types.recommendation._deserialize_json(
            data["recommendation"]
        )
    return out
