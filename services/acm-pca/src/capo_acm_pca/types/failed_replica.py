"""Generated from Smithy shape ``com.amazonaws.acmpca#FailedReplica``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.aws_region
    import capo_acm_pca.types.replica_failure_reason
    import capo_acm_pca.types.string


class FailedReplica(TypedDict, closed=True):
    region: "capo_acm_pca.types.aws_region.AwsRegion"
    """<p>The replica Region where the request failed.</p>"""
    failure_reason: "capo_acm_pca.types.replica_failure_reason.ReplicaFailureReason"
    """<p>The reason Amazon Web Services Private CA could not create the replica. Valid values:</p> <ul> <li> <p> <code>CONFLICT</code> – The Region already has a replica of the CA. You don't need to retry this Region.</p> </li> <li> <p> <code>INVALID_TAG</code> – A tag for the replica is not valid. Fix the tag, and then retry the Region.</p> </li> <li> <p> <code>LIMIT_EXCEEDED</code> – The Region is at its quota for CAs. Delete a CA in the Region or request a quota increase, and then retry the Region.</p> </li> <li> <p> <code>OTHER</code> – The request failed for another reason. For details, see <code>Message</code>.</p> </li> <li> <p> <code>REQUEST_IN_PROGRESS</code> – An earlier request with the same idempotency token hasn't finished. Retry the Region later.</p> </li> <li> <p> <code>REQUEST_TIMED_OUT</code> – The request for the Region didn't finish in time. Retry the Region.</p> </li> </ul>"""
    message: "capo_acm_pca.types.string.String"
    """<p>A description of the failure.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FailedReplica) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    import capo_acm_pca.types.replica_failure_reason

    out["FailureReason"] = (
        capo_acm_pca.types.replica_failure_reason.serialize_aws_json_1_1(
            value["failure_reason"]
        )
    )
    out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> FailedReplica:
    out: FailedReplica = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("FailureReason") is not None:
        import capo_acm_pca.types.replica_failure_reason

        out["failure_reason"] = (
            capo_acm_pca.types.replica_failure_reason.deserialize_aws_json_1_1(
                data["FailureReason"]
            )
        )
    else:
        import typing

        out["failure_reason"] = typing.cast(
            "capo_acm_pca.types.replica_failure_reason.ReplicaFailureReason", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FailedReplica) -> dict:
    out: dict = {}
    out["Region"] = value["region"]
    import capo_acm_pca.types.replica_failure_reason

    out["FailureReason"] = capo_acm_pca.types.replica_failure_reason.serialize_cbor(
        value["failure_reason"]
    )
    out["Message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> FailedReplica:
    out: FailedReplica = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    if data.get("FailureReason") is not None:
        import capo_acm_pca.types.replica_failure_reason

        out["failure_reason"] = (
            capo_acm_pca.types.replica_failure_reason.deserialize_cbor(
                data["FailureReason"]
            )
        )
    else:
        import typing

        out["failure_reason"] = typing.cast(
            "capo_acm_pca.types.replica_failure_reason.ReplicaFailureReason", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
