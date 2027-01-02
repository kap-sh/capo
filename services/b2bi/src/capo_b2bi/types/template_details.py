"""Generated from Smithy shape ``com.amazonaws.b2bi#TemplateDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_b2bi.errors import SerializationError
from capo_b2bi.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_b2bi.types.x12_details


class TemplateDetailsX12Member(TypedDict, closed=True):
    x12: "capo_b2bi.types.x12_details.X12Details"


TemplateDetails: TypeAlias = TemplateDetailsX12Member | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TemplateDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TemplateDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "x12" in value:
        import capo_b2bi.types.x12_details

        return {
            "x12": capo_b2bi.types.x12_details._serialize_aws_json_1_0(value["x12"])
        }
    else:
        raise SerializationError("TemplateDetails: no variant present")
