"""Generated from Smithy shape ``com.amazonaws.redshift#PartnerIntegrationInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.partner_integration_info

PartnerIntegrationInfoList: TypeAlias = list[
    "capo_redshift.types.partner_integration_info.PartnerIntegrationInfo"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PartnerIntegrationInfoList:
    import capo_redshift.types.partner_integration_info

    out: PartnerIntegrationInfoList = []
    for child in el.findall("PartnerIntegrationInfo"):
        out.append(
            capo_redshift.types.partner_integration_info._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PartnerIntegrationInfoList:
    import capo_redshift.types.partner_integration_info

    out: PartnerIntegrationInfoList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.partner_integration_info._deserialize_query(child)
        )
    return out
