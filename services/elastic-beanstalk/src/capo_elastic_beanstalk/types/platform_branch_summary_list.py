"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformBranchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_branch_summary

PlatformBranchSummaryList: TypeAlias = list[
    "capo_elastic_beanstalk.types.platform_branch_summary.PlatformBranchSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PlatformBranchSummaryList:
    import capo_elastic_beanstalk.types.platform_branch_summary

    out: PlatformBranchSummaryList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.platform_branch_summary._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PlatformBranchSummaryList:
    import capo_elastic_beanstalk.types.platform_branch_summary

    out: PlatformBranchSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.platform_branch_summary._deserialize_query(
                child
            )
        )
    return out
