"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetSegmentEstimateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.estimate_status
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.status_code
    import capo_customer_profiles.types.string1_to255


class GetSegmentEstimateResponse(TypedDict, closed=True):
    domain_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The unique name of the domain.</p>"""
    estimate_id: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The <code>QueryId</code> which is the same as the value passed in <code>QueryId</code>.</p>"""
    status: NotRequired["capo_customer_profiles.types.estimate_status.EstimateStatus"]
    """<p>The current status of the query.</p>"""
    estimate: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The estimated number of profiles contained in the segment.</p>"""
    message: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>The error message if there is any error.</p>"""
    status_code: "capo_customer_profiles.types.status_code.StatusCode"
    """<p>The status code of the segment estimate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSegmentEstimateResponse:
    out: GetSegmentEstimateResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("EstimateId") is not None:
        out["estimate_id"] = data["EstimateId"]
    if data.get("Status") is not None:
        import capo_customer_profiles.types.estimate_status

        out["status"] = capo_customer_profiles.types.estimate_status._deserialize_json(
            data["Status"]
        )
    if data.get("Estimate") is not None:
        out["estimate"] = data["Estimate"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
