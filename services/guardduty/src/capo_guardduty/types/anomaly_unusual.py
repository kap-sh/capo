"""Generated from Smithy shape ``com.amazonaws.guardduty#AnomalyUnusual``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.behavior


class AnomalyUnusual(TypedDict, closed=True):
    behavior: NotRequired["capo_guardduty.types.behavior.Behavior"]
    """<p>The behavior of the anomalous activity that caused GuardDuty to generate the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalyUnusual:
    out: AnomalyUnusual = {}  # type: ignore[typeddict-item]
    if data.get("behavior") is not None:
        import capo_guardduty.types.behavior

        out["behavior"] = capo_guardduty.types.behavior._deserialize_json(
            data["behavior"]
        )
    return out
