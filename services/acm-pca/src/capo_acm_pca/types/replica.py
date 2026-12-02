"""Generated from Smithy shape ``com.amazonaws.acmpca#Replica``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.arn
    import capo_acm_pca.types.aws_region
    import capo_acm_pca.types.certificate_authority_status
    import capo_acm_pca.types.failure_reason


class Replica(TypedDict, closed=True):
    arn: NotRequired["capo_acm_pca.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the replica.</p>"""
    region: NotRequired["capo_acm_pca.types.aws_region.AwsRegion"]
    """<p>The Amazon Web Services Region of the replica.</p>"""
    status: NotRequired[
        "capo_acm_pca.types.certificate_authority_status.CertificateAuthorityStatus"
    ]
    """<p>The status of the replica. Valid values:</p> <ul> <li> <p> <code>CREATING</code> – Amazon Web Services Private CA is creating the replica.</p> </li> <li> <p> <code>ACTIVE</code> – The replica is active.</p> </li> <li> <p> <code>DISABLED</code> – The replica is disabled.</p> </li> <li> <p> <code>FAILED</code> – Amazon Web Services Private CA could not create the replica. For the cause, see <code>FailureReason</code>.</p> </li> </ul>"""
    failure_reason: NotRequired["capo_acm_pca.types.failure_reason.FailureReason"]
    """<p>The reason Amazon Web Services Private CA could not create the replica.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Replica) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "region" in value:
        out["Region"] = value["region"]
    if "status" in value:
        import capo_acm_pca.types.certificate_authority_status

        out["Status"] = (
            capo_acm_pca.types.certificate_authority_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "failure_reason" in value:
        import capo_acm_pca.types.failure_reason

        out["FailureReason"] = capo_acm_pca.types.failure_reason.serialize_aws_json_1_1(
            value["failure_reason"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> Replica:
    out: Replica = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("Status") is not None:
        import capo_acm_pca.types.certificate_authority_status

        out["status"] = (
            capo_acm_pca.types.certificate_authority_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        import capo_acm_pca.types.failure_reason

        out["failure_reason"] = (
            capo_acm_pca.types.failure_reason.deserialize_aws_json_1_1(
                data["FailureReason"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Replica) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "region" in value:
        out["Region"] = value["region"]
    if "status" in value:
        import capo_acm_pca.types.certificate_authority_status

        out["Status"] = capo_acm_pca.types.certificate_authority_status.serialize_cbor(
            value["status"]
        )
    if "failure_reason" in value:
        import capo_acm_pca.types.failure_reason

        out["FailureReason"] = capo_acm_pca.types.failure_reason.serialize_cbor(
            value["failure_reason"]
        )
    return out


def deserialize_cbor(data: dict) -> Replica:
    out: Replica = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("Status") is not None:
        import capo_acm_pca.types.certificate_authority_status

        out["status"] = (
            capo_acm_pca.types.certificate_authority_status.deserialize_cbor(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        import capo_acm_pca.types.failure_reason

        out["failure_reason"] = capo_acm_pca.types.failure_reason.deserialize_cbor(
            data["FailureReason"]
        )
    return out
