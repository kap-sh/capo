"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeFlywheelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.flywheel_properties


class DescribeFlywheelResponse(TypedDict, closed=True):
    flywheel_properties: NotRequired[
        "capo_comprehend.types.flywheel_properties.FlywheelProperties"
    ]
    """<p>The flywheel properties.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFlywheelResponse:
    out: DescribeFlywheelResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelProperties") is not None:
        import capo_comprehend.types.flywheel_properties

        out["flywheel_properties"] = (
            capo_comprehend.types.flywheel_properties._deserialize_aws_json_1_1(
                data["FlywheelProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeFlywheelResponse:
    out: DescribeFlywheelResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelProperties") is not None:
        import capo_comprehend.types.flywheel_properties

        out["flywheel_properties"] = (
            capo_comprehend.types.flywheel_properties._deserialize_cbor(
                data["FlywheelProperties"]
            )
        )
    return out
