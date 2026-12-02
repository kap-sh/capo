"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationHyperPodClustersAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_opt_in_status
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.timestamp


class CapacityReservationHyperPodClustersAssociation(TypedDict, closed=True):
    status: NotRequired[
        "capo_sagemaker.types.capacity_reservation_opt_in_status.CapacityReservationOptInStatus"
    ]
    """<p>The status of the association. Valid values:</p> <dl> <dt>Pending</dt> <dd> <p>SageMaker AI is adding or removing the association.</p> </dd> <dt>Active</dt> <dd> <p>The resources are associated with the SageMaker Capacity Reservation and can use its instances.</p> </dd> <dt>Inactive</dt> <dd> <p>The resources are not associated with the SageMaker Capacity Reservation.</p> </dd> </dl>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The reason that the most recent attempt to add or remove the association failed. This value is returned only when the most recent attempt failed. After a failure to add the association, the status is <code>Inactive</code>. After a failure to remove the association, the status is <code>Active</code>.</p>"""
    associated_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when SageMaker AI started the current association. This time resets when you add the association again after it was removed or after it failed.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(
    value: CapacityReservationHyperPodClustersAssociation,
) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.capacity_reservation_opt_in_status

        out["Status"] = (
            capo_sagemaker.types.capacity_reservation_opt_in_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "associated_time" in value:
        import capo_sagemaker.types.timestamp

        out["AssociatedTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["associated_time"]
        )
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> CapacityReservationHyperPodClustersAssociation:
    out: CapacityReservationHyperPodClustersAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.capacity_reservation_opt_in_status

        out["status"] = (
            capo_sagemaker.types.capacity_reservation_opt_in_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("AssociatedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["associated_time"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["AssociatedTime"]
            )
        )
    return out
