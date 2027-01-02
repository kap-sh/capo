"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#LaunchTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.launch_template

LaunchTemplateList: TypeAlias = list[
    "capo_elastic_beanstalk.types.launch_template.LaunchTemplate"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LaunchTemplateList:
    import capo_elastic_beanstalk.types.launch_template

    out: LaunchTemplateList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.launch_template._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LaunchTemplateList:
    import capo_elastic_beanstalk.types.launch_template

    out: LaunchTemplateList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.launch_template._deserialize_query(child)
        )
    return out
