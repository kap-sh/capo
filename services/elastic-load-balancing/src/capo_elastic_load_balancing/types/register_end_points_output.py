"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#RegisterEndPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.instances


class RegisterEndPointsOutput(TypedDict, closed=True):
    instances: NotRequired["capo_elastic_load_balancing.types.instances.Instances"]
    """<p>The updated list of instances for the load balancer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RegisterEndPointsOutput:
    out: RegisterEndPointsOutput = {}  # type: ignore[typeddict-item]
    child_instances = el.find("Instances")
    if child_instances is not None:
        import capo_elastic_load_balancing.types.instances

        out["instances"] = (
            capo_elastic_load_balancing.types.instances._deserialize_query(
                child_instances
            )
        )
    return out
