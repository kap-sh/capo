"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionDefaultCacheBehavior``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsCloudFrontDistributionDefaultCacheBehavior(TypedDict, closed=True):
    viewer_protocol_policy: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The protocol that viewers can use to access the files in an origin. You can specify the following options:</p> <ul> <li> <p> <code>allow-all</code> - Viewers can use HTTP or HTTPS.</p> </li> <li> <p> <code>redirect-to-https</code> - CloudFront responds to HTTP requests with an HTTP status code of 301 (Moved Permanently) and the HTTPS URL. The viewer then uses the new URL to resubmit.</p> </li> <li> <p> <code>https-only</code> - CloudFront responds to HTTP request with an HTTP status code of 403 (Forbidden).</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFrontDistributionDefaultCacheBehavior) -> dict:
    out: dict = {}
    if "viewer_protocol_policy" in value:
        out["ViewerProtocolPolicy"] = value["viewer_protocol_policy"]
    return out


def _deserialize_json(data: dict) -> AwsCloudFrontDistributionDefaultCacheBehavior:
    out: AwsCloudFrontDistributionDefaultCacheBehavior = {}  # type: ignore[typeddict-item]
    if data.get("ViewerProtocolPolicy") is not None:
        out["viewer_protocol_policy"] = data["ViewerProtocolPolicy"]
    return out
