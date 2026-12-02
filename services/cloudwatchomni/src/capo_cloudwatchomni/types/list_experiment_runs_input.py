"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListExperimentRunsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.next_token


class ListExperimentRunsInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment to list runs for."""
    max_results: NotRequired["int"]
    """The maximum number of runs to return in one page, from 1 to 100. Defaults to 50."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListExperimentRunsInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListExperimentRunsInput:
    out: ListExperimentRunsInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
