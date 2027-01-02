"""Generated from Smithy shape ``com.amazonaws.codestarconnections#ProviderType``."""

from typing import Literal, TypeAlias, cast

ProviderType: TypeAlias = Literal[
    "Bitbucket",
    "GitHub",
    "GitHubEnterpriseServer",
    "GitLab",
    "GitLabSelfManaged",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProviderType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ProviderType:
    return cast(ProviderType, data)
