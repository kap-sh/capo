"""Generated from Smithy shape ``com.amazonaws.acm#DomainValidationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.domain_validation

DomainValidationList: TypeAlias = list[
    "capo_acm.types.domain_validation.DomainValidation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DomainValidationList:
    import capo_acm.types.domain_validation

    out: DomainValidationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.domain_validation._deserialize_aws_json_1_1(item))
    return out
