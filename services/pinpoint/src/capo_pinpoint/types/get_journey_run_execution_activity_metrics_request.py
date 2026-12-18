"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetJourneyRunExecutionActivityMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetJourneyRunExecutionActivityMetricsRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    journey_activity_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the journey activity.</p>"""
    journey_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the journey.</p>"""
    next_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The <code/> string that specifies which page of results to return in a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    page_size: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The maximum number of items to include in each page of a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    run_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the journey run.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetJourneyRunExecutionActivityMetricsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetJourneyRunExecutionActivityMetricsRequest:
    out: GetJourneyRunExecutionActivityMetricsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("JourneyActivityId") is not None:
        out["journey_activity_id"] = data["JourneyActivityId"]
    else:
        out["journey_activity_id"] = ""
    if data.get("JourneyId") is not None:
        out["journey_id"] = data["JourneyId"]
    else:
        out["journey_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    else:
        out["run_id"] = ""
    return out
