"""Generated from Smithy shape ``com.amazonaws.connect#UpdateEmailAddressMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.email_address_arn
    import capo_connect.types.email_address_id


class UpdateEmailAddressMetadataResponse(TypedDict, closed=True):
    email_address_id: NotRequired["capo_connect.types.email_address_id.EmailAddressId"]
    """<p>The identifier of the email address.</p>"""
    email_address_arn: NotRequired[
        "capo_connect.types.email_address_arn.EmailAddressArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateEmailAddressMetadataResponse:
    out: UpdateEmailAddressMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmailAddressId") is not None:
        out["email_address_id"] = data["EmailAddressId"]
    if data.get("EmailAddressArn") is not None:
        out["email_address_arn"] = data["EmailAddressArn"]
    return out
