"""Generated from Smithy shape ``com.amazonaws.b2bi#ConversionTargetFormatDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_b2bi.errors import SerializationError
from capo_b2bi.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_b2bi.types.x12_details


class ConversionTargetFormatDetailsX12Member(TypedDict, closed=True):
    x12: "capo_b2bi.types.x12_details.X12Details"


ConversionTargetFormatDetails: TypeAlias = (
    ConversionTargetFormatDetailsX12Member | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConversionTargetFormatDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConversionTargetFormatDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "x12" in value:
        import capo_b2bi.types.x12_details

        return {
            "x12": capo_b2bi.types.x12_details._serialize_aws_json_1_0(value["x12"])
        }
    else:
        raise SerializationError("ConversionTargetFormatDetails: no variant present")
