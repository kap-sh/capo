"""Generated from Smithy shape ``com.amazonaws.groundstation#AzElSegmentsData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import SerializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.az_el_segments
    import capo_groundstation.types.s3_object


class AzElSegmentsDataS3ObjectMember(TypedDict, closed=True):
    s3Object: "capo_groundstation.types.s3_object.S3Object"


class AzElSegmentsDataAzElDataMember(TypedDict, closed=True):
    azElData: "capo_groundstation.types.az_el_segments.AzElSegments"


AzElSegmentsData: TypeAlias = (
    AzElSegmentsDataS3ObjectMember | AzElSegmentsDataAzElDataMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AzElSegmentsData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AzElSegmentsData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3Object" in value:
        import capo_groundstation.types.s3_object

        return {
            "s3Object": capo_groundstation.types.s3_object._serialize_json(
                value["s3Object"]
            )
        }
    elif "azElData" in value:
        import capo_groundstation.types.az_el_segments

        return {
            "azElData": capo_groundstation.types.az_el_segments._serialize_json(
                value["azElData"]
            )
        }
    else:
        raise SerializationError("AzElSegmentsData: no variant present")
