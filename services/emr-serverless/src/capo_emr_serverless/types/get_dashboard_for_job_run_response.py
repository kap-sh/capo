"""Generated from Smithy shape ``com.amazonaws.emrserverless#GetDashboardForJobRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.url


class GetDashboardForJobRunResponse(TypedDict, closed=True):
    url: NotRequired["capo_emr_serverless.types.url.Url"]
    """<p>The URL to view job run's dashboard.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDashboardForJobRunResponse:
    out: GetDashboardForJobRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
