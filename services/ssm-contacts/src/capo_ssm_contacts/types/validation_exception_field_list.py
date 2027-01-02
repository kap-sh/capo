"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_ssm_contacts.types.validation_exception_field.ValidationExceptionField"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidationExceptionFieldList:
    import capo_ssm_contacts.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.validation_exception_field._deserialize_aws_json_1_1(
                item
            )
        )
    return out
