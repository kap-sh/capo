"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CreateListenerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.listeners


class CreateListenerOutput(TypedDict, closed=True):
    listeners: NotRequired["capo_elastic_load_balancing_v2.types.listeners.Listeners"]
    """<p>Information about the listener.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateListenerOutput:
    out: CreateListenerOutput = {}  # type: ignore[typeddict-item]
    child_listeners = el.find("Listeners")
    if child_listeners is not None:
        import capo_elastic_load_balancing_v2.types.listeners

        out["listeners"] = (
            capo_elastic_load_balancing_v2.types.listeners._deserialize_query(
                child_listeners
            )
        )
    return out
