"""Generated from Smithy shape ``com.amazonaws.directoryservice#DeleteTrustRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.delete_associated_conditional_forwarder
    import capo_directory_service.types.trust_id


class DeleteTrustRequest(TypedDict, closed=True):
    trust_id: "capo_directory_service.types.trust_id.TrustId"
    """<p>The Trust ID of the trust relationship to be deleted.</p>"""
    delete_associated_conditional_forwarder: NotRequired[
        "capo_directory_service.types.delete_associated_conditional_forwarder.DeleteAssociatedConditionalForwarder"
    ]
    """<p>Delete a conditional forwarder as part of a DeleteTrustRequest.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTrustRequest) -> dict:
    out: dict = {}
    out["TrustId"] = value["trust_id"]
    if "delete_associated_conditional_forwarder" in value:
        out["DeleteAssociatedConditionalForwarder"] = value[
            "delete_associated_conditional_forwarder"
        ]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteTrustRequest) -> dict:
    out: dict = {}
    out["TrustId"] = value["trust_id"]
    if "delete_associated_conditional_forwarder" in value:
        out["DeleteAssociatedConditionalForwarder"] = value[
            "delete_associated_conditional_forwarder"
        ]
    return out
