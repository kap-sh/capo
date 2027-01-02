"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionOriginS3OriginConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsCloudFrontDistributionOriginS3OriginConfig(TypedDict, closed=True):
    origin_access_identity: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The CloudFront origin access identity to associate with the origin.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFrontDistributionOriginS3OriginConfig) -> dict:
    out: dict = {}
    if "origin_access_identity" in value:
        out["OriginAccessIdentity"] = value["origin_access_identity"]
    return out


def _deserialize_json(data: dict) -> AwsCloudFrontDistributionOriginS3OriginConfig:
    out: AwsCloudFrontDistributionOriginS3OriginConfig = {}  # type: ignore[typeddict-item]
    if data.get("OriginAccessIdentity") is not None:
        out["origin_access_identity"] = data["OriginAccessIdentity"]
    return out
