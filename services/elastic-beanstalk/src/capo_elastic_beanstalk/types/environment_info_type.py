"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentInfoType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

EnvironmentInfoType: TypeAlias = Literal[
    "tail",
    "bundle",
    "analyze",
]


# --- awsQuery ser/de ---
def _to_query_text(value: EnvironmentInfoType) -> str:
    return value


def _from_query_text(text: str) -> EnvironmentInfoType:
    return cast(EnvironmentInfoType, text)


def _serialize_query(
    value: EnvironmentInfoType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> EnvironmentInfoType:
    return _from_query_text(el.text or "")
