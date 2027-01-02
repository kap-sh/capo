"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationOptionPossibleValues``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.configuration_option_possible_value

ConfigurationOptionPossibleValues: TypeAlias = list[
    "capo_elastic_beanstalk.types.configuration_option_possible_value.ConfigurationOptionPossibleValue"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ConfigurationOptionPossibleValues:
    out: ConfigurationOptionPossibleValues = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ConfigurationOptionPossibleValues:
    out: ConfigurationOptionPossibleValues = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
