"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#ListEarthObservationJobInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.earth_observation_job_status
    import capo_sagemaker_geospatial.types.next_token
    import capo_sagemaker_geospatial.types.sort_order


class ListEarthObservationJobInput(TypedDict, closed=True):
    status_equals: NotRequired[
        "capo_sagemaker_geospatial.types.earth_observation_job_status.EarthObservationJobStatus"
    ]
    """<p>A filter that retrieves only jobs with a specific status.</p>"""
    sort_order: NotRequired["capo_sagemaker_geospatial.types.sort_order.SortOrder"]
    """<p>An optional value that specifies whether you want the results sorted in <code>Ascending</code> or <code>Descending</code> order.</p>"""
    sort_by: NotRequired["str"]
    """<p>The parameter by which to sort the results.</p>"""
    next_token: NotRequired["capo_sagemaker_geospatial.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""
    max_results: NotRequired["int"]
    """<p>The total number of items to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListEarthObservationJobInput) -> dict:
    out: dict = {}
    if "status_equals" in value:
        out["StatusEquals"] = value["status_equals"]
    if "sort_order" in value:
        out["SortOrder"] = value["sort_order"]
    if "sort_by" in value:
        out["SortBy"] = value["sort_by"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def _redact_sensitive(value: ListEarthObservationJobInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
