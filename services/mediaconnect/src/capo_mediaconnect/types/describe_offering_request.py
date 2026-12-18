"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeOfferingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.offering_arn


class DescribeOfferingRequest(TypedDict, closed=True):
    offering_arn: "capo_mediaconnect.types.offering_arn.OfferingArn"
    """<p> The ARN of the offering.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeOfferingRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeOfferingRequest:
    out: DescribeOfferingRequest = {}  # type: ignore[typeddict-item]
    if data.get("OfferingArn") is not None:
        out["offering_arn"] = data["OfferingArn"]
    else:
        out["offering_arn"] = ""
    return out
