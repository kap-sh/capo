"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationOptionValueType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ConfigurationOptionValueType: TypeAlias = Literal[
    "Scalar",
    "List",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ConfigurationOptionValueType:
    return cast(ConfigurationOptionValueType, text)


def _deserialize_query(el: Element) -> ConfigurationOptionValueType:
    return _from_query_text(el.text or "")
