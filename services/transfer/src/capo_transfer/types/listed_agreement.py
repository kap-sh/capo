"""Generated from Smithy shape ``com.amazonaws.transfer#ListedAgreement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.agreement_id
    import capo_transfer.types.agreement_status_type
    import capo_transfer.types.arn
    import capo_transfer.types.description
    import capo_transfer.types.profile_id
    import capo_transfer.types.server_id


class ListedAgreement(TypedDict, closed=True):
    arn: NotRequired["capo_transfer.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the specified agreement.</p>"""
    agreement_id: NotRequired["capo_transfer.types.agreement_id.AgreementId"]
    """<p>A unique identifier for the agreement. This identifier is returned when you create an agreement.</p>"""
    description: NotRequired["capo_transfer.types.description.Description"]
    """<p>The current description for the agreement. You can change it by calling the <code>UpdateAgreement</code> operation and providing a new description. </p>"""
    status: NotRequired["capo_transfer.types.agreement_status_type.AgreementStatusType"]
    """<p>The agreement can be either <code>ACTIVE</code> or <code>INACTIVE</code>.</p>"""
    server_id: NotRequired["capo_transfer.types.server_id.ServerId"]
    """<p>The unique identifier for the agreement.</p>"""
    local_profile_id: NotRequired["capo_transfer.types.profile_id.ProfileId"]
    """<p>A unique identifier for the AS2 local profile.</p>"""
    partner_profile_id: NotRequired["capo_transfer.types.profile_id.ProfileId"]
    """<p>A unique identifier for the partner profile.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListedAgreement:
    out: ListedAgreement = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AgreementId") is not None:
        out["agreement_id"] = data["AgreementId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_transfer.types.agreement_status_type

        out["status"] = (
            capo_transfer.types.agreement_status_type._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ServerId") is not None:
        out["server_id"] = data["ServerId"]
    if data.get("LocalProfileId") is not None:
        out["local_profile_id"] = data["LocalProfileId"]
    if data.get("PartnerProfileId") is not None:
        out["partner_profile_id"] = data["PartnerProfileId"]
    return out
