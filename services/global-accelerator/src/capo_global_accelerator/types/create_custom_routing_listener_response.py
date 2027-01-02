"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CreateCustomRoutingListenerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_listener


class CreateCustomRoutingListenerResponse(TypedDict, closed=True):
    listener: NotRequired[
        "capo_global_accelerator.types.custom_routing_listener.CustomRoutingListener"
    ]
    """<p>The listener that you've created for a custom routing accelerator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCustomRoutingListenerResponse:
    out: CreateCustomRoutingListenerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Listener") is not None:
        import capo_global_accelerator.types.custom_routing_listener

        out["listener"] = (
            capo_global_accelerator.types.custom_routing_listener._deserialize_aws_json_1_1(
                data["Listener"]
            )
        )
    return out
