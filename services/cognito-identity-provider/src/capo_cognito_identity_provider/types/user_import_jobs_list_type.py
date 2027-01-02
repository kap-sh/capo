"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UserImportJobsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.user_import_job_type

UserImportJobsListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.user_import_job_type.UserImportJobType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserImportJobsListType:
    import capo_cognito_identity_provider.types.user_import_job_type

    out: UserImportJobsListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.user_import_job_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
