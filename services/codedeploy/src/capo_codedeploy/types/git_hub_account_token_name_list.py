"""Generated from Smithy shape ``com.amazonaws.codedeploy#GitHubAccountTokenNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.git_hub_account_token_name

GitHubAccountTokenNameList: TypeAlias = list[
    "capo_codedeploy.types.git_hub_account_token_name.GitHubAccountTokenName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GitHubAccountTokenNameList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GitHubAccountTokenNameList:
    return [item for item in data if item is not None]
