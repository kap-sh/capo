"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeEndPointStateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.instance_states


class DescribeEndPointStateOutput(TypedDict, closed=True):
    instance_states: NotRequired[
        "capo_elastic_load_balancing.types.instance_states.InstanceStates"
    ]
    """<p>Information about the health of the instances.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeEndPointStateOutput:
    out: DescribeEndPointStateOutput = {}  # type: ignore[typeddict-item]
    child_instance_states = el.find("InstanceStates")
    if child_instance_states is not None:
        import capo_elastic_load_balancing.types.instance_states

        out["instance_states"] = (
            capo_elastic_load_balancing.types.instance_states._deserialize_query(
                child_instance_states
            )
        )
    return out
