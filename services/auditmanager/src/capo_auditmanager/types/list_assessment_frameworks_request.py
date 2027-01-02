"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListAssessmentFrameworksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.framework_type
    import capo_auditmanager.types.max_results
    import capo_auditmanager.types.token


class ListAssessmentFrameworksRequest(TypedDict, closed=True):
    framework_type: "capo_auditmanager.types.framework_type.FrameworkType"
    """<p> The type of framework, such as a standard framework or a custom framework. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p> The pagination token that's used to fetch the next set of results. </p>"""
    max_results: NotRequired["capo_auditmanager.types.max_results.MaxResults"]
    """<p> Represents the maximum number of results on a page or for an API request call. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAssessmentFrameworksRequest) -> dict:
    out: dict = {}
    return out
