"""Generated from Smithy shape ``com.amazonaws.omics#DeleteS3AccessPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.s3_access_point_arn


class DeleteS3AccessPolicyRequest(TypedDict, closed=True):
    s3_access_point_arn: "capo_omics.types.s3_access_point_arn.S3AccessPointArn"
    """<p>The S3 access point ARN that has the access policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteS3AccessPolicyRequest) -> dict:
    out: dict = {}
    return out
