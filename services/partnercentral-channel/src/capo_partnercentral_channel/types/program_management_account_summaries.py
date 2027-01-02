"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ProgramManagementAccountSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.program_management_account_summary

ProgramManagementAccountSummaries: TypeAlias = list[
    "capo_partnercentral_channel.types.program_management_account_summary.ProgramManagementAccountSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProgramManagementAccountSummaries:
    import capo_partnercentral_channel.types.program_management_account_summary

    out: ProgramManagementAccountSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_channel.types.program_management_account_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
