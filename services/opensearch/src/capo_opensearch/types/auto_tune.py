"""Generated from Smithy shape ``com.amazonaws.opensearch#AutoTune``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.auto_tune_details
    import capo_opensearch.types.auto_tune_type


class AutoTune(TypedDict, closed=True):
    auto_tune_type: NotRequired["capo_opensearch.types.auto_tune_type.AutoTuneType"]
    """<p>The type of Auto-Tune action.</p>"""
    auto_tune_details: NotRequired[
        "capo_opensearch.types.auto_tune_details.AutoTuneDetails"
    ]
    """<p>Details about an Auto-Tune action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoTune:
    out: AutoTune = {}  # type: ignore[typeddict-item]
    if data.get("AutoTuneType") is not None:
        import capo_opensearch.types.auto_tune_type

        out["auto_tune_type"] = capo_opensearch.types.auto_tune_type._deserialize_json(
            data["AutoTuneType"]
        )
    if data.get("AutoTuneDetails") is not None:
        import capo_opensearch.types.auto_tune_details

        out["auto_tune_details"] = (
            capo_opensearch.types.auto_tune_details._deserialize_json(
                data["AutoTuneDetails"]
            )
        )
    return out
