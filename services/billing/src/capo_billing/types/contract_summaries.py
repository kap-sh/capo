"""Generated from Smithy shape ``com.amazonaws.billing#ContractSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.contract_summary

ContractSummaries: TypeAlias = list[
    "capo_billing.types.contract_summary.ContractSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ContractSummaries:
    import capo_billing.types.contract_summary

    out: ContractSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_billing.types.contract_summary._deserialize_aws_json_1_0(item))
    return out
