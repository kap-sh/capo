"""Generated from Smithy shape ``com.amazonaws.opensearch#AutoTuneOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.auto_tune_state
    import capo_opensearch.types.boolean
    import capo_opensearch.types.string


class AutoTuneOptionsOutput(TypedDict, closed=True):
    state: NotRequired["capo_opensearch.types.auto_tune_state.AutoTuneState"]
    """<p>The current state of Auto-Tune on the domain.</p>"""
    error_message: NotRequired["capo_opensearch.types.string.String"]
    """<p>Any errors that occurred while enabling or disabling Auto-Tune.</p>"""
    use_off_peak_window: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether the domain's off-peak window will be used to deploy Auto-Tune changes rather than a maintenance schedule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoTuneOptionsOutput:
    out: AutoTuneOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_opensearch.types.auto_tune_state

        out["state"] = capo_opensearch.types.auto_tune_state._deserialize_json(
            data["State"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("UseOffPeakWindow") is not None:
        out["use_off_peak_window"] = data["UseOffPeakWindow"]
    return out
