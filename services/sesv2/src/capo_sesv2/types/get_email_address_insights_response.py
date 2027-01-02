"""Generated from Smithy shape ``com.amazonaws.sesv2#GetEmailAddressInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.mailbox_validation


class GetEmailAddressInsightsResponse(TypedDict, closed=True):
    mailbox_validation: NotRequired[
        "capo_sesv2.types.mailbox_validation.MailboxValidation"
    ]
    """<p>Detailed validation results for the email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEmailAddressInsightsResponse:
    out: GetEmailAddressInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MailboxValidation") is not None:
        import capo_sesv2.types.mailbox_validation

        out["mailbox_validation"] = (
            capo_sesv2.types.mailbox_validation._deserialize_json(
                data["MailboxValidation"]
            )
        )
    return out
