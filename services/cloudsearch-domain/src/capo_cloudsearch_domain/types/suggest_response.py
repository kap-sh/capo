"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SuggestResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.suggest_model
    import capo_cloudsearch_domain.types.suggest_status


class SuggestResponse(TypedDict, closed=True):
    status: NotRequired["capo_cloudsearch_domain.types.suggest_status.SuggestStatus"]
    """<p>The status of a <code>SuggestRequest</code>. Contains the resource ID (<code>rid</code>) and how long it took to process the request (<code>timems</code>).</p>"""
    suggest: NotRequired["capo_cloudsearch_domain.types.suggest_model.SuggestModel"]
    """<p>Container for the matching search suggestion information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuggestResponse:
    out: SuggestResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_cloudsearch_domain.types.suggest_status

        out["status"] = capo_cloudsearch_domain.types.suggest_status._deserialize_json(
            data["status"]
        )
    if data.get("suggest") is not None:
        import capo_cloudsearch_domain.types.suggest_model

        out["suggest"] = capo_cloudsearch_domain.types.suggest_model._deserialize_json(
            data["suggest"]
        )
    return out
