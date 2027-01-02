"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformFrameworks``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_framework

PlatformFrameworks: TypeAlias = list[
    "capo_elastic_beanstalk.types.platform_framework.PlatformFramework"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PlatformFrameworks:
    import capo_elastic_beanstalk.types.platform_framework

    out: PlatformFrameworks = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.platform_framework._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PlatformFrameworks:
    import capo_elastic_beanstalk.types.platform_framework

    out: PlatformFrameworks = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.platform_framework._deserialize_query(child)
        )
    return out
