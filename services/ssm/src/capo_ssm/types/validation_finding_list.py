"""Generated from Smithy shape ``com.amazonaws.ssm#ValidationFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.validation_finding

ValidationFindingList: TypeAlias = list[
    "capo_ssm.types.validation_finding.ValidationFinding"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ValidationFindingList:
    import capo_ssm.types.validation_finding

    out: ValidationFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.validation_finding._deserialize_aws_json_1_1(item))
    return out
