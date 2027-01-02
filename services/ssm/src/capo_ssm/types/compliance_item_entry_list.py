"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceItemEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.compliance_item_entry

ComplianceItemEntryList: TypeAlias = list[
    "capo_ssm.types.compliance_item_entry.ComplianceItemEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceItemEntryList) -> list:
    import capo_ssm.types.compliance_item_entry

    out: list = []
    for item in value:
        out.append(capo_ssm.types.compliance_item_entry._serialize_aws_json_1_1(item))
    return out
