"""Generated from Smithy shape ``com.amazonaws.workmail#PersonalAccessTokenSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.personal_access_token_summary

PersonalAccessTokenSummaryList: TypeAlias = list[
    "capo_workmail.types.personal_access_token_summary.PersonalAccessTokenSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PersonalAccessTokenSummaryList:
    import capo_workmail.types.personal_access_token_summary

    out: PersonalAccessTokenSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.personal_access_token_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
