"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#LaunchConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.launch_configuration

LaunchConfigurationList: TypeAlias = list[
    "capo_elastic_beanstalk.types.launch_configuration.LaunchConfiguration"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LaunchConfigurationList:
    import capo_elastic_beanstalk.types.launch_configuration

    out: LaunchConfigurationList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.launch_configuration._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LaunchConfigurationList:
    import capo_elastic_beanstalk.types.launch_configuration

    out: LaunchConfigurationList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.launch_configuration._deserialize_query(child)
        )
    return out
