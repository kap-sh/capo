"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CreateAcceleratorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.accelerator


class CreateAcceleratorResponse(TypedDict, closed=True):
    accelerator: NotRequired["capo_global_accelerator.types.accelerator.Accelerator"]
    """<p>The accelerator that is created by specifying a listener and the supported IP address types.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAcceleratorResponse:
    out: CreateAcceleratorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Accelerator") is not None:
        import capo_global_accelerator.types.accelerator

        out["accelerator"] = (
            capo_global_accelerator.types.accelerator._deserialize_aws_json_1_1(
                data["Accelerator"]
            )
        )
    return out
