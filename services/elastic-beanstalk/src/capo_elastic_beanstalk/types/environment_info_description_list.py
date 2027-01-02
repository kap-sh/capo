"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentInfoDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_info_description

EnvironmentInfoDescriptionList: TypeAlias = list[
    "capo_elastic_beanstalk.types.environment_info_description.EnvironmentInfoDescription"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EnvironmentInfoDescriptionList:
    import capo_elastic_beanstalk.types.environment_info_description

    out: EnvironmentInfoDescriptionList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.environment_info_description._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> EnvironmentInfoDescriptionList:
    import capo_elastic_beanstalk.types.environment_info_description

    out: EnvironmentInfoDescriptionList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.environment_info_description._deserialize_query(
                child
            )
        )
    return out
