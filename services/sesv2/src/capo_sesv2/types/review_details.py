"""Generated from Smithy shape ``com.amazonaws.sesv2#ReviewDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.case_id
    import capo_sesv2.types.review_status


class ReviewDetails(TypedDict, closed=True):
    status: NotRequired["capo_sesv2.types.review_status.ReviewStatus"]
    """<p>The status of the latest review of your account. The status can be one of the following:</p> <ul> <li> <p> <code>PENDING</code> – We have received your appeal and are in the process of reviewing it.</p> </li> <li> <p> <code>GRANTED</code> – Your appeal has been reviewed and your production access has been granted.</p> </li> <li> <p> <code>DENIED</code> – Your appeal has been reviewed and your production access has been denied.</p> </li> <li> <p> <code>FAILED</code> – An internal error occurred and we didn't receive your appeal. You can submit your appeal again.</p> </li> </ul>"""
    case_id: NotRequired["capo_sesv2.types.case_id.CaseId"]
    """<p>The associated support center case ID (if any).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReviewDetails:
    out: ReviewDetails = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sesv2.types.review_status

        out["status"] = capo_sesv2.types.review_status._deserialize_json(data["Status"])
    if data.get("CaseId") is not None:
        out["case_id"] = data["CaseId"]
    return out
