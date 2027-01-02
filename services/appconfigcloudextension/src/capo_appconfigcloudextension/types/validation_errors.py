"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ValidationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.validation_error

ValidationErrors: TypeAlias = list[
    "capo_appconfigcloudextension.types.validation_error.ValidationError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidationErrors:
    import capo_appconfigcloudextension.types.validation_error

    out: ValidationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfigcloudextension.types.validation_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
