"""Generated from Smithy shape ``com.amazonaws.route53recoverycluster#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_cluster.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_route53_recovery_cluster.types.validation_exception_field.ValidationExceptionField"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ValidationExceptionFieldList:
    import capo_route53_recovery_cluster.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_cluster.types.validation_exception_field._deserialize_aws_json_1_0(
                item
            )
        )
    return out
