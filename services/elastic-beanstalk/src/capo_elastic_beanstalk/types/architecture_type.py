"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ArchitectureType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ArchitectureType: TypeAlias = Literal[
    "amd64",
    "arm64",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ArchitectureType) -> str:
    return value


def _from_query_text(text: str) -> ArchitectureType:
    return cast(ArchitectureType, text)


def _serialize_query(
    value: ArchitectureType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ArchitectureType:
    return _from_query_text(el.text or "")
