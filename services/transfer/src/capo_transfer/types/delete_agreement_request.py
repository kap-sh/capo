"""Generated from Smithy shape ``com.amazonaws.transfer#DeleteAgreementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.agreement_id
    import capo_transfer.types.server_id


class DeleteAgreementRequest(TypedDict, closed=True):
    agreement_id: "capo_transfer.types.agreement_id.AgreementId"
    """<p>A unique identifier for the agreement. This identifier is returned when you create an agreement.</p>"""
    server_id: "capo_transfer.types.server_id.ServerId"
    """<p>The server identifier associated with the agreement that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteAgreementRequest) -> dict:
    out: dict = {}
    out["AgreementId"] = value["agreement_id"]
    out["ServerId"] = value["server_id"]
    return out
