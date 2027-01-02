"""Generated from Smithy shape ``com.amazonaws.rds#SourceType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

SourceType: TypeAlias = Literal[
    "db-instance",
    "db-parameter-group",
    "db-security-group",
    "db-snapshot",
    "db-cluster",
    "db-cluster-snapshot",
    "custom-engine-version",
    "db-proxy",
    "blue-green-deployment",
    "db-shard-group",
    "zero-etl",
    "db-cluster-group",
    "integration-s3tables",
    "db-cluster-group-snapshot",
    "data-group",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SourceType) -> str:
    return value


def _from_query_text(text: str) -> SourceType:
    return cast(SourceType, text)


def _serialize_query(
    value: SourceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> SourceType:
    return _from_query_text(el.text or "")
