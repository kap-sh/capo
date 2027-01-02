"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListUserImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.pagination_key_type
    import capo_cognito_identity_provider.types.user_import_jobs_list_type


class ListUserImportJobsResponse(TypedDict, closed=True):
    user_import_jobs: NotRequired[
        "capo_cognito_identity_provider.types.user_import_jobs_list_type.UserImportJobsListType"
    ]
    """<p>An array of user import jobs from the requested user pool. For each, the response includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload.</p>"""
    pagination_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key_type.PaginationKeyType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUserImportJobsResponse:
    out: ListUserImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserImportJobs") is not None:
        import capo_cognito_identity_provider.types.user_import_jobs_list_type

        out["user_import_jobs"] = (
            capo_cognito_identity_provider.types.user_import_jobs_list_type._deserialize_aws_json_1_1(
                data["UserImportJobs"]
            )
        )
    if data.get("PaginationToken") is not None:
        out["pagination_token"] = data["PaginationToken"]
    return out
