"""Generated from Smithy shape ``com.amazonaws.workmail#PersonalAccessTokenScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.personal_access_token_scope

PersonalAccessTokenScopeList: TypeAlias = list[
    "capo_workmail.types.personal_access_token_scope.PersonalAccessTokenScope"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PersonalAccessTokenScopeList:
    return [item for item in data if item is not None]
