"""Generated from Smithy shape ``com.amazonaws.redshift#SupportedPlatformsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.supported_platform

SupportedPlatformsList: TypeAlias = list[
    "capo_redshift.types.supported_platform.SupportedPlatform"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SupportedPlatformsList:
    import capo_redshift.types.supported_platform

    out: SupportedPlatformsList = []
    for child in el.findall("SupportedPlatform"):
        out.append(capo_redshift.types.supported_platform._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SupportedPlatformsList:
    import capo_redshift.types.supported_platform

    out: SupportedPlatformsList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.supported_platform._deserialize_query(child))
    return out
