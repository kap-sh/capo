"""Generated from Smithy shape ``com.amazonaws.b2bi#OutputSampleFileSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_b2bi.errors import SerializationError
from capo_b2bi.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_b2bi.types.s3_location


class OutputSampleFileSourceFileLocationMember(TypedDict, closed=True):
    fileLocation: "capo_b2bi.types.s3_location.S3Location"


OutputSampleFileSource: TypeAlias = (
    OutputSampleFileSourceFileLocationMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OutputSampleFileSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OutputSampleFileSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "fileLocation" in value:
        import capo_b2bi.types.s3_location

        return {
            "fileLocation": capo_b2bi.types.s3_location._serialize_aws_json_1_0(
                value["fileLocation"]
            )
        }
    else:
        raise SerializationError("OutputSampleFileSource: no variant present")
