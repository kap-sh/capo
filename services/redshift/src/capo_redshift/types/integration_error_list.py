"""Generated from Smithy shape ``com.amazonaws.redshift#IntegrationErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.integration_error

IntegrationErrorList: TypeAlias = list[
    "capo_redshift.types.integration_error.IntegrationError"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> IntegrationErrorList:
    import capo_redshift.types.integration_error

    out: IntegrationErrorList = []
    for child in el.findall("IntegrationError"):
        out.append(capo_redshift.types.integration_error.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> IntegrationErrorList:
    import capo_redshift.types.integration_error

    out: IntegrationErrorList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.integration_error.deserialize_query(child))
    return out
