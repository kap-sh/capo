"""Generated from Smithy shape ``com.amazonaws.workmail#OrganizationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.organization_summary

OrganizationSummaries: TypeAlias = list[
    "capo_workmail.types.organization_summary.OrganizationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationSummaries:
    import capo_workmail.types.organization_summary

    out: OrganizationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.organization_summary._deserialize_aws_json_1_1(item)
        )
    return out
