"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#LoadBalancerList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.load_balancer

LoadBalancerList: TypeAlias = list[
    "capo_elastic_beanstalk.types.load_balancer.LoadBalancer"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadBalancerList:
    import capo_elastic_beanstalk.types.load_balancer

    out: LoadBalancerList = []
    for child in el.findall("member"):
        out.append(capo_elastic_beanstalk.types.load_balancer._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerList:
    import capo_elastic_beanstalk.types.load_balancer

    out: LoadBalancerList = []
    for child in parent.findall(tag):
        out.append(capo_elastic_beanstalk.types.load_balancer._deserialize_query(child))
    return out
