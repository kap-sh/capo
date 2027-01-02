"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceAssociationOutputLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.s3_output_location


class InstanceAssociationOutputLocation(TypedDict, closed=True):
    s3_location: NotRequired["capo_ssm.types.s3_output_location.S3OutputLocation"]
    """<p>An S3 bucket where you want to store the results of this request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceAssociationOutputLocation) -> dict:
    out: dict = {}
    if "s3_location" in value:
        import capo_ssm.types.s3_output_location

        out["S3Location"] = capo_ssm.types.s3_output_location._serialize_aws_json_1_1(
            value["s3_location"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InstanceAssociationOutputLocation:
    out: InstanceAssociationOutputLocation = {}  # type: ignore[typeddict-item]
    if data.get("S3Location") is not None:
        import capo_ssm.types.s3_output_location

        out["s3_location"] = (
            capo_ssm.types.s3_output_location._deserialize_aws_json_1_1(
                data["S3Location"]
            )
        )
    return out
