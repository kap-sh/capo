"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationOptionValueType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ConfigurationOptionValueType: TypeAlias = Literal[
    "Scalar",
    "List",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ConfigurationOptionValueType:
    return cast(ConfigurationOptionValueType, text)


def deserialize_query(el: Element) -> ConfigurationOptionValueType:
    return from_query_text(el.text or "")
