"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_summary

PlatformSummaryList: TypeAlias = list[
    "capo_elastic_beanstalk.types.platform_summary.PlatformSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PlatformSummaryList:
    import capo_elastic_beanstalk.types.platform_summary

    out: PlatformSummaryList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.platform_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PlatformSummaryList:
    import capo_elastic_beanstalk.types.platform_summary

    out: PlatformSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.platform_summary._deserialize_query(child)
        )
    return out
