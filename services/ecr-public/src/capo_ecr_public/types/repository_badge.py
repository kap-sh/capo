"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryBadge``."""

from typing import Literal, TypeAlias, cast

RepositoryBadge: TypeAlias = Literal[
    "FIPS",
    "STIG",
    "SIGNED",
    "SBOM",
    "CIS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RepositoryBadge) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> RepositoryBadge:
    return cast(RepositoryBadge, data)
