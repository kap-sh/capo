"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryCategory``."""

from typing import Literal, TypeAlias, cast

RepositoryCategory: TypeAlias = Literal[
    "BASE_IMAGES",
    "APPLICATION_RUNTIMES",
    "DATABASES",
    "AI_ML",
    "NETWORKING",
    "SECURITY",
    "MONITORING",
    "CI_CD_TOOLS",
    "KUBERNETES_EXTENSIONS",
    "WEB_SERVERS",
    "STREAMING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryCategory) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RepositoryCategory:
    return cast(RepositoryCategory, data)
