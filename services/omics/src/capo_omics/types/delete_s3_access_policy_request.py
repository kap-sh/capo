"""Generated from Smithy shape ``com.amazonaws.omics#DeleteS3AccessPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.s3_access_point_arn


class DeleteS3AccessPolicyRequest(TypedDict, closed=True):
    s3_access_point_arn: "capo_omics.types.s3_access_point_arn.S3AccessPointArn"
    """<p>The S3 access point ARN that has the access policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteS3AccessPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteS3AccessPolicyRequest:
    out: DeleteS3AccessPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("s3AccessPointArn") is not None:
        out["s3_access_point_arn"] = data["s3AccessPointArn"]
    else:
        out["s3_access_point_arn"] = ""
    return out
