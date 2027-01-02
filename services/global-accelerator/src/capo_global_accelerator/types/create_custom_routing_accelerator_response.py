"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CreateCustomRoutingAcceleratorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_accelerator


class CreateCustomRoutingAcceleratorResponse(TypedDict, closed=True):
    accelerator: NotRequired[
        "capo_global_accelerator.types.custom_routing_accelerator.CustomRoutingAccelerator"
    ]
    """<p>The accelerator that is created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCustomRoutingAcceleratorResponse:
    out: CreateCustomRoutingAcceleratorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Accelerator") is not None:
        import capo_global_accelerator.types.custom_routing_accelerator

        out["accelerator"] = (
            capo_global_accelerator.types.custom_routing_accelerator._deserialize_aws_json_1_1(
                data["Accelerator"]
            )
        )
    return out
