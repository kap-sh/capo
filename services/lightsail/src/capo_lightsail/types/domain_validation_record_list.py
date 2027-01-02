"""Generated from Smithy shape ``com.amazonaws.lightsail#DomainValidationRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.domain_validation_record

DomainValidationRecordList: TypeAlias = list[
    "capo_lightsail.types.domain_validation_record.DomainValidationRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DomainValidationRecordList:
    import capo_lightsail.types.domain_validation_record

    out: DomainValidationRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.domain_validation_record._deserialize_aws_json_1_1(
                item
            )
        )
    return out
