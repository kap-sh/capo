"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#UpdateAcceleratorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.accelerator


class UpdateAcceleratorResponse(TypedDict, closed=True):
    accelerator: NotRequired["capo_global_accelerator.types.accelerator.Accelerator"]
    """<p>Information about the updated accelerator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateAcceleratorResponse:
    out: UpdateAcceleratorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Accelerator") is not None:
        import capo_global_accelerator.types.accelerator

        out["accelerator"] = (
            capo_global_accelerator.types.accelerator._deserialize_aws_json_1_1(
                data["Accelerator"]
            )
        )
    return out
