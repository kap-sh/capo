"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#StartVerificationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.verification_details


class StartVerificationRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This prevents duplicate verification processes from being started accidentally.</p>"""
    verification_details: NotRequired[
        "capo_partnercentral_account.types.verification_details.VerificationDetails"
    ]
    """<p>The specific details required for the verification process, including business information for business verification or personal information for registrant verification.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartVerificationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "verification_details" in value:
        import capo_partnercentral_account.types.verification_details

        out["VerificationDetails"] = (
            capo_partnercentral_account.types.verification_details._serialize_aws_json_1_0(
                value["verification_details"]
            )
        )
    return out


def _redact_sensitive(value: StartVerificationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "verification_details" in value:
        import capo_partnercentral_account.types.verification_details

        out["verification_details"] = (
            capo_partnercentral_account.types.verification_details._redact_sensitive(
                value["verification_details"]
            )
        )
    return out
