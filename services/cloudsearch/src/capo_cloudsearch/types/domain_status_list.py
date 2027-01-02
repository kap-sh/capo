"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DomainStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudsearch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_status

DomainStatusList: TypeAlias = list["capo_cloudsearch.types.domain_status.DomainStatus"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DomainStatusList:
    import capo_cloudsearch.types.domain_status

    out: DomainStatusList = []
    for child in el.findall("member"):
        out.append(capo_cloudsearch.types.domain_status._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DomainStatusList:
    import capo_cloudsearch.types.domain_status

    out: DomainStatusList = []
    for child in parent.findall(tag):
        out.append(capo_cloudsearch.types.domain_status._deserialize_query(child))
    return out
