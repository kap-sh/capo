"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ValidationExceptionFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.validation_exception_field

ValidationExceptionFields: TypeAlias = list[
    "capo_mwaa_serverless.types.validation_exception_field.ValidationExceptionField"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ValidationExceptionFields:
    import capo_mwaa_serverless.types.validation_exception_field

    out: ValidationExceptionFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mwaa_serverless.types.validation_exception_field._deserialize_aws_json_1_0(
                item
            )
        )
    return out
