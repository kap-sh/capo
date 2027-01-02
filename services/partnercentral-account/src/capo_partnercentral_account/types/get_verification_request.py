"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetVerificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.verification_type


class GetVerificationRequest(TypedDict, closed=True):
    verification_type: (
        "capo_partnercentral_account.types.verification_type.VerificationType"
    )
    """<p>The type of verification to retrieve information for. Valid values include business verification for company registration details and registrant verification for individual identity confirmation.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetVerificationRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.verification_type

    out["VerificationType"] = (
        capo_partnercentral_account.types.verification_type._serialize_aws_json_1_0(
            value["verification_type"]
        )
    )
    return out
