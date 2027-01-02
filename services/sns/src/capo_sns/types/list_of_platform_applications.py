"""Generated from Smithy shape ``com.amazonaws.sns#ListOfPlatformApplications``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.platform_application

ListOfPlatformApplications: TypeAlias = list[
    "capo_sns.types.platform_application.PlatformApplication"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListOfPlatformApplications:
    import capo_sns.types.platform_application

    out: ListOfPlatformApplications = []
    for child in el.findall("member"):
        out.append(capo_sns.types.platform_application._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ListOfPlatformApplications:
    import capo_sns.types.platform_application

    out: ListOfPlatformApplications = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.platform_application._deserialize_query(child))
    return out
