"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#DisassociateMpaTeamInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.mpa_operation
    import capo_payment_cryptography.types.mpa_requester_comment


class DisassociateMpaTeamInput(TypedDict, closed=True):
    action: "capo_payment_cryptography.types.mpa_operation.MpaOperation"
    """<p>The protected operation to disassociate from the MPA team. Currently, the only supported value is <code>IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE</code>.</p>"""
    requester_comment: NotRequired[
        "capo_payment_cryptography.types.mpa_requester_comment.MpaRequesterComment"
    ]
    """<p>The comment from the requester explaining the reason for the disassociation.</p> <important> <p>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.</p> </important>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateMpaTeamInput) -> dict:
    out: dict = {}
    import capo_payment_cryptography.types.mpa_operation

    out["Action"] = (
        capo_payment_cryptography.types.mpa_operation._serialize_aws_json_1_0(
            value["action"]
        )
    )
    if "requester_comment" in value:
        out["RequesterComment"] = value["requester_comment"]
    return out


def _redact_sensitive(value: DisassociateMpaTeamInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "requester_comment" in value:
        out["requester_comment"] = "*** Sensitive Data Redacted ***"
    return out
