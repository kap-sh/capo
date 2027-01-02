"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeUserImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_import_job_type


class DescribeUserImportJobResponse(TypedDict, closed=True):
    user_import_job: NotRequired[
        "capo_cognito_identity_provider.types.user_import_job_type.UserImportJobType"
    ]
    """<p>The details of the user import job. Includes logging destination, status, and the Amazon S3 pre-signed URL for CSV upload.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUserImportJobResponse:
    out: DescribeUserImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserImportJob") is not None:
        import capo_cognito_identity_provider.types.user_import_job_type

        out["user_import_job"] = (
            capo_cognito_identity_provider.types.user_import_job_type._deserialize_aws_json_1_1(
                data["UserImportJob"]
            )
        )
    return out
