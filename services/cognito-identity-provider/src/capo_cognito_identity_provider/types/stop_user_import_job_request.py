"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#StopUserImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_import_job_id_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class StopUserImportJobRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool that you want to stop.</p>"""
    job_id: "capo_cognito_identity_provider.types.user_import_job_id_type.UserImportJobIdType"
    """<p>The ID of a running user import job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopUserImportJobRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    out["JobId"] = value["job_id"]
    return out
