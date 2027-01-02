"""Generated from Smithy shape ``com.amazonaws.ses#ConfigurationSets``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.configuration_set

ConfigurationSets: TypeAlias = list["capo_ses.types.configuration_set.ConfigurationSet"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ConfigurationSets:
    import capo_ses.types.configuration_set

    out: ConfigurationSets = []
    for child in el.findall("member"):
        out.append(capo_ses.types.configuration_set._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ConfigurationSets:
    import capo_ses.types.configuration_set

    out: ConfigurationSets = []
    for child in parent.findall(tag):
        out.append(capo_ses.types.configuration_set._deserialize_query(child))
    return out
