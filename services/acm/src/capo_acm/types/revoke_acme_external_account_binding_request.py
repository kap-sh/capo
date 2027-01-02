"""Generated from Smithy shape ``com.amazonaws.acm#RevokeAcmeExternalAccountBindingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_external_account_binding_arn


class RevokeAcmeExternalAccountBindingRequest(TypedDict, closed=True):
    acme_external_account_binding_arn: (
        "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn"
    )
    """<p>The Amazon Resource Name (ARN) of the ACME external account binding to revoke.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RevokeAcmeExternalAccountBindingRequest) -> dict:
    out: dict = {}
    out["AcmeExternalAccountBindingArn"] = value["acme_external_account_binding_arn"]
    return out
