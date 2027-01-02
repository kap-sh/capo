"""Generated from Smithy shape ``com.amazonaws.sesv2#MailboxValidation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_address_insights_mailbox_evaluations
    import capo_sesv2.types.email_address_insights_verdict


class MailboxValidation(TypedDict, closed=True):
    is_valid: NotRequired[
        "capo_sesv2.types.email_address_insights_verdict.EmailAddressInsightsVerdict"
    ]
    """<p>Overall validity assessment with a conﬁdence verdict.</p>"""
    evaluations: NotRequired[
        "capo_sesv2.types.email_address_insights_mailbox_evaluations.EmailAddressInsightsMailboxEvaluations"
    ]
    """<p>Specific validation checks performed on the email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MailboxValidation:
    out: MailboxValidation = {}  # type: ignore[typeddict-item]
    if data.get("IsValid") is not None:
        import capo_sesv2.types.email_address_insights_verdict

        out["is_valid"] = (
            capo_sesv2.types.email_address_insights_verdict._deserialize_json(
                data["IsValid"]
            )
        )
    if data.get("Evaluations") is not None:
        import capo_sesv2.types.email_address_insights_mailbox_evaluations

        out["evaluations"] = (
            capo_sesv2.types.email_address_insights_mailbox_evaluations._deserialize_json(
                data["Evaluations"]
            )
        )
    return out
