"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyListenerAttributesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.listener_attributes


class ModifyListenerAttributesOutput(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_elastic_load_balancing_v2.types.listener_attributes.ListenerAttributes"
    ]
    """<p>Information about the listener attributes.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyListenerAttributesOutput:
    out: ModifyListenerAttributesOutput = {}  # type: ignore[typeddict-item]
    child_attributes = el.find("Attributes")
    if child_attributes is not None:
        import capo_elastic_load_balancing_v2.types.listener_attributes

        out["attributes"] = (
            capo_elastic_load_balancing_v2.types.listener_attributes._deserialize_query(
                child_attributes
            )
        )
    return out
