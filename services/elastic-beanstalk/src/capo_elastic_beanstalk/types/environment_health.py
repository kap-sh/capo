"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentHealth``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

EnvironmentHealth: TypeAlias = Literal[
    "Green",
    "Yellow",
    "Red",
    "Grey",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EnvironmentHealth:
    return cast(EnvironmentHealth, text)


def _deserialize_query(el: Element) -> EnvironmentHealth:
    return _from_query_text(el.text or "")
