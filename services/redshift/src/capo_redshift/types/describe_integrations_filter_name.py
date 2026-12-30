"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeIntegrationsFilterName``."""

from typing import Literal, TypeAlias

DescribeIntegrationsFilterName: TypeAlias = Literal[
    "integration-arn",
    "source-arn",
    "source-types",
    "status",
]


# --- awsQuery ser/de ---
def to_query_text(value: DescribeIntegrationsFilterName) -> str:
    return value


def serialize_query(
    value: DescribeIntegrationsFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
