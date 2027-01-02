"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListUploadJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.token
    import capo_customer_profiles.types.upload_jobs_list


class ListUploadJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token to use to retrieve the next page of results. </p>"""
    items: NotRequired["capo_customer_profiles.types.upload_jobs_list.UploadJobsList"]
    """<p>The list of upload jobs for the specified domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUploadJobsResponse:
    out: ListUploadJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.upload_jobs_list

        out["items"] = capo_customer_profiles.types.upload_jobs_list._deserialize_json(
            data["Items"]
        )
    return out
