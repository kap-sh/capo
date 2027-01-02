"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#TriggerList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.trigger

TriggerList: TypeAlias = list["capo_elastic_beanstalk.types.trigger.Trigger"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TriggerList:
    import capo_elastic_beanstalk.types.trigger

    out: TriggerList = []
    for child in el.findall("member"):
        out.append(capo_elastic_beanstalk.types.trigger._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TriggerList:
    import capo_elastic_beanstalk.types.trigger

    out: TriggerList = []
    for child in parent.findall(tag):
        out.append(capo_elastic_beanstalk.types.trigger._deserialize_query(child))
    return out
