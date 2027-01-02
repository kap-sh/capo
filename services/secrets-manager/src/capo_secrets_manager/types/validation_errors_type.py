"""Generated from Smithy shape ``com.amazonaws.secretsmanager#ValidationErrorsType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.validation_errors_entry

ValidationErrorsType: TypeAlias = list[
    "capo_secrets_manager.types.validation_errors_entry.ValidationErrorsEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidationErrorsType:
    import capo_secrets_manager.types.validation_errors_entry

    out: ValidationErrorsType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_secrets_manager.types.validation_errors_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
