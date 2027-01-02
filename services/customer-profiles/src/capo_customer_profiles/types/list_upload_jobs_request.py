"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListUploadJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.max_size500
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.token


class ListUploadJobsRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain to list upload jobs for. </p>"""
    max_results: NotRequired["capo_customer_profiles.types.max_size500.MaxSize500"]
    """<p>The maximum number of upload jobs to return per page. </p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListUploadJobsRequest) -> dict:
    out: dict = {}
    return out
