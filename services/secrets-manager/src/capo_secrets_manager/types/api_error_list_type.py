"""Generated from Smithy shape ``com.amazonaws.secretsmanager#APIErrorListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.api_error_type

APIErrorListType: TypeAlias = list[
    "capo_secrets_manager.types.api_error_type.APIErrorType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> APIErrorListType:
    import capo_secrets_manager.types.api_error_type

    out: APIErrorListType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_secrets_manager.types.api_error_type._deserialize_aws_json_1_1(item)
        )
    return out
