"""Generated from Smithy shape ``com.amazonaws.proton#EnvironmentAccountConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.environment_account_connection_summary

EnvironmentAccountConnectionSummaryList: TypeAlias = list[
    "capo_proton.types.environment_account_connection_summary.EnvironmentAccountConnectionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EnvironmentAccountConnectionSummaryList:
    import capo_proton.types.environment_account_connection_summary

    out: EnvironmentAccountConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.environment_account_connection_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
