"""Generated from Smithy shape ``com.amazonaws.redshift#HsmConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.hsm_configuration

HsmConfigurationList: TypeAlias = list[
    "capo_redshift.types.hsm_configuration.HsmConfiguration"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> HsmConfigurationList:
    import capo_redshift.types.hsm_configuration

    out: HsmConfigurationList = []
    for child in el.findall("HsmConfiguration"):
        out.append(capo_redshift.types.hsm_configuration._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> HsmConfigurationList:
    import capo_redshift.types.hsm_configuration

    out: HsmConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.hsm_configuration._deserialize_query(child))
    return out
