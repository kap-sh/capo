"""Generated from Smithy shape ``com.amazonaws.iot#OutgoingCertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_account_id
    import capo_iot.types.certificate_arn
    import capo_iot.types.certificate_id
    import capo_iot.types.date_type
    import capo_iot.types.message


class OutgoingCertificate(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_iot.types.certificate_arn.CertificateArn"]
    """<p>The certificate ARN.</p>"""
    certificate_id: NotRequired["capo_iot.types.certificate_id.CertificateId"]
    """<p>The certificate ID.</p>"""
    transferred_to: NotRequired["capo_iot.types.aws_account_id.AwsAccountId"]
    """<p>The Amazon Web Services account to which the transfer was made.</p>"""
    transfer_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date the transfer was initiated.</p>"""
    transfer_message: NotRequired["capo_iot.types.message.Message"]
    """<p>The transfer message.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The certificate creation date.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OutgoingCertificate:
    out: OutgoingCertificate = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("certificateId") is not None:
        out["certificate_id"] = data["certificateId"]
    if data.get("transferredTo") is not None:
        out["transferred_to"] = data["transferredTo"]
    if data.get("transferDate") is not None:
        import capo_iot.types.date_type

        out["transfer_date"] = capo_iot.types.date_type._deserialize_json(
            data["transferDate"]
        )
    if data.get("transferMessage") is not None:
        out["transfer_message"] = data["transferMessage"]
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    return out
