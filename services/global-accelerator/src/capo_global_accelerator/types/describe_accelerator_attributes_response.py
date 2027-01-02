"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DescribeAcceleratorAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.accelerator_attributes


class DescribeAcceleratorAttributesResponse(TypedDict, closed=True):
    accelerator_attributes: NotRequired[
        "capo_global_accelerator.types.accelerator_attributes.AcceleratorAttributes"
    ]
    """<p>The attributes of the accelerator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAcceleratorAttributesResponse:
    out: DescribeAcceleratorAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AcceleratorAttributes") is not None:
        import capo_global_accelerator.types.accelerator_attributes

        out["accelerator_attributes"] = (
            capo_global_accelerator.types.accelerator_attributes._deserialize_aws_json_1_1(
                data["AcceleratorAttributes"]
            )
        )
    return out
