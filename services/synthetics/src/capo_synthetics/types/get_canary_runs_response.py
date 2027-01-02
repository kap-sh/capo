"""Generated from Smithy shape ``com.amazonaws.synthetics#GetCanaryRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.canary_runs
    import capo_synthetics.types.token


class GetCanaryRunsResponse(TypedDict, closed=True):
    canary_runs: NotRequired["capo_synthetics.types.canary_runs.CanaryRuns"]
    """<p>An array of structures. Each structure contains the details of one of the retrieved canary runs.</p>"""
    next_token: NotRequired["capo_synthetics.types.token.Token"]
    """<p>A token that indicates that there is more data available. You can use this token in a subsequent <code>GetCanaryRuns</code> operation to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCanaryRunsResponse:
    out: GetCanaryRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CanaryRuns") is not None:
        import capo_synthetics.types.canary_runs

        out["canary_runs"] = capo_synthetics.types.canary_runs._deserialize_json(
            data["CanaryRuns"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
