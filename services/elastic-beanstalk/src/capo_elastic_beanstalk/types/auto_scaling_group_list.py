"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#AutoScalingGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.auto_scaling_group

AutoScalingGroupList: TypeAlias = list[
    "capo_elastic_beanstalk.types.auto_scaling_group.AutoScalingGroup"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> AutoScalingGroupList:
    import capo_elastic_beanstalk.types.auto_scaling_group

    out: AutoScalingGroupList = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.auto_scaling_group.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> AutoScalingGroupList:
    import capo_elastic_beanstalk.types.auto_scaling_group

    out: AutoScalingGroupList = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.auto_scaling_group.deserialize_query(child)
        )
    return out
