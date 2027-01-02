"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails(
    TypedDict, closed=True
):
    directory_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The ID of the Active Directory used for authentication. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails,
) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails:
    out: AwsEc2ClientVpnEndpointAuthenticationOptionsActiveDirectoryDetails = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    return out
