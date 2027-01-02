"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#RegisterAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.iam_resources
    import capo_iotfleetwise.types.timestream_resources


class RegisterAccountRequest(TypedDict, closed=True):
    timestream_resources: NotRequired[
        "capo_iotfleetwise.types.timestream_resources.TimestreamResources"
    ]
    iam_resources: NotRequired["capo_iotfleetwise.types.iam_resources.IamResources"]
    """<p>The IAM resource that allows Amazon Web Services IoT FleetWise to send data to Amazon Timestream.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegisterAccountRequest) -> dict:
    out: dict = {}
    if "timestream_resources" in value:
        import capo_iotfleetwise.types.timestream_resources

        out["timestreamResources"] = (
            capo_iotfleetwise.types.timestream_resources._serialize_aws_json_1_0(
                value["timestream_resources"]
            )
        )
    if "iam_resources" in value:
        import capo_iotfleetwise.types.iam_resources

        out["iamResources"] = (
            capo_iotfleetwise.types.iam_resources._serialize_aws_json_1_0(
                value["iam_resources"]
            )
        )
    return out
