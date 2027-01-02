"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#SourceRepository``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

SourceRepository: TypeAlias = Literal[
    "CodeCommit",
    "S3",
]


# --- awsQuery ser/de ---
def _to_query_text(value: SourceRepository) -> str:
    return value


def _from_query_text(text: str) -> SourceRepository:
    return cast(SourceRepository, text)


def _serialize_query(
    value: SourceRepository, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> SourceRepository:
    return _from_query_text(el.text or "")
