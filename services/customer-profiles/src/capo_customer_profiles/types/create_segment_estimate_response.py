"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateSegmentEstimateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.status_code
    import capo_customer_profiles.types.string1_to255


class CreateSegmentEstimateResponse(TypedDict, closed=True):
    domain_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The unique name of the domain.</p>"""
    estimate_id: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>A unique identifier for the resource. The value can be passed to <code>GetSegmentEstimate</code> to retrieve the result of segment estimate status.</p>"""
    status_code: "capo_customer_profiles.types.status_code.StatusCode"
    """<p>The status code for the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSegmentEstimateResponse:
    out: CreateSegmentEstimateResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("EstimateId") is not None:
        out["estimate_id"] = data["EstimateId"]
    return out
