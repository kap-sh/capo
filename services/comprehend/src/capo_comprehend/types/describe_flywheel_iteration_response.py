"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeFlywheelIterationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.flywheel_iteration_properties


class DescribeFlywheelIterationResponse(TypedDict, closed=True):
    flywheel_iteration_properties: NotRequired[
        "capo_comprehend.types.flywheel_iteration_properties.FlywheelIterationProperties"
    ]
    """<p>The configuration properties of a flywheel iteration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFlywheelIterationResponse:
    out: DescribeFlywheelIterationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelIterationProperties") is not None:
        import capo_comprehend.types.flywheel_iteration_properties

        out["flywheel_iteration_properties"] = (
            capo_comprehend.types.flywheel_iteration_properties._deserialize_aws_json_1_1(
                data["FlywheelIterationProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeFlywheelIterationResponse:
    out: DescribeFlywheelIterationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelIterationProperties") is not None:
        import capo_comprehend.types.flywheel_iteration_properties

        out["flywheel_iteration_properties"] = (
            capo_comprehend.types.flywheel_iteration_properties._deserialize_cbor(
                data["FlywheelIterationProperties"]
            )
        )
    return out
