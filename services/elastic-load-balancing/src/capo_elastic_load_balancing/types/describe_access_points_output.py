"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeAccessPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_descriptions
    import capo_elastic_load_balancing.types.marker


class DescribeAccessPointsOutput(TypedDict, closed=True):
    load_balancer_descriptions: NotRequired[
        "capo_elastic_load_balancing.types.load_balancer_descriptions.LoadBalancerDescriptions"
    ]
    """<p>Information about the load balancers.</p>"""
    next_marker: NotRequired["capo_elastic_load_balancing.types.marker.Marker"]
    """<p>The marker to use when requesting the next set of results. If there are no additional results, the string is empty.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAccessPointsOutput:
    out: DescribeAccessPointsOutput = {}  # type: ignore[typeddict-item]
    child_load_balancer_descriptions = el.find("LoadBalancerDescriptions")
    if child_load_balancer_descriptions is not None:
        import capo_elastic_load_balancing.types.load_balancer_descriptions

        out["load_balancer_descriptions"] = (
            capo_elastic_load_balancing.types.load_balancer_descriptions._deserialize_query(
                child_load_balancer_descriptions
            )
        )
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    return out
