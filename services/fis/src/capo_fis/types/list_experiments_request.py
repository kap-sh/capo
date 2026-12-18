"""Generated from Smithy shape ``com.amazonaws.fis#ListExperimentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_id
    import capo_fis.types.list_experiments_max_results
    import capo_fis.types.next_token


class ListExperimentsRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_fis.types.list_experiments_max_results.ListExperimentsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_fis.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    experiment_template_id: NotRequired[
        "capo_fis.types.experiment_template_id.ExperimentTemplateId"
    ]
    """<p>The ID of the experiment template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListExperimentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListExperimentsRequest:
    out: ListExperimentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("experimentTemplateId") is not None:
        out["experiment_template_id"] = data["experimentTemplateId"]
    return out
