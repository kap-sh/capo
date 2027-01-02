"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AutoTuneOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.auto_tune_state
    import capo_elasticsearch_service.types.string


class AutoTuneOptionsOutput(TypedDict, closed=True):
    state: NotRequired["capo_elasticsearch_service.types.auto_tune_state.AutoTuneState"]
    """<p>Specifies the <code>AutoTuneState</code> for the Elasticsearch domain.</p>"""
    error_message: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>Specifies the error message while enabling or disabling the Auto-Tune.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoTuneOptionsOutput:
    out: AutoTuneOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_elasticsearch_service.types.auto_tune_state

        out["state"] = (
            capo_elasticsearch_service.types.auto_tune_state._deserialize_json(
                data["State"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
