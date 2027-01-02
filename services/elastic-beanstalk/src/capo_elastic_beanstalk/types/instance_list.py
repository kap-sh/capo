"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.instance

InstanceList: TypeAlias = list["capo_elastic_beanstalk.types.instance.Instance"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InstanceList:
    import capo_elastic_beanstalk.types.instance

    out: InstanceList = []
    for child in el.findall("member"):
        out.append(capo_elastic_beanstalk.types.instance._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> InstanceList:
    import capo_elastic_beanstalk.types.instance

    out: InstanceList = []
    for child in parent.findall(tag):
        out.append(capo_elastic_beanstalk.types.instance._deserialize_query(child))
    return out
