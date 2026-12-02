"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationEndpointsAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_endpoint_sharing
    import capo_sagemaker.types.capacity_reservation_match_criteria
    import capo_sagemaker.types.capacity_reservation_ml_reservation_id
    import capo_sagemaker.types.capacity_reservation_opt_in_status
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.ml_reservation_arn
    import capo_sagemaker.types.timestamp


class CapacityReservationEndpointsAssociation(TypedDict, closed=True):
    ml_reservation_id: NotRequired[
        "capo_sagemaker.types.capacity_reservation_ml_reservation_id.CapacityReservationMlReservationId"
    ]
    """<p>The name of the ML capacity reservation. The name is the last part of the ML capacity reservation ARN.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.capacity_reservation_opt_in_status.CapacityReservationOptInStatus"
    ]
    """<p>The status of the association. Valid values:</p> <dl> <dt>Pending</dt> <dd> <p>SageMaker AI is adding or removing the association.</p> </dd> <dt>Active</dt> <dd> <p>The resources are associated with the SageMaker Capacity Reservation and can use its instances.</p> </dd> <dt>Inactive</dt> <dd> <p>The resources are not associated with the SageMaker Capacity Reservation.</p> </dd> </dl>"""
    match_criteria: NotRequired[
        "capo_sagemaker.types.capacity_reservation_match_criteria.CapacityReservationMatchCriteria"
    ]
    """<p>How endpoints in your account match the ML capacity reservation. Valid values:</p> <dl> <dt>Open</dt> <dd> <p>Endpoints in your account use the ML capacity reservation automatically when their instance type matches. You don't specify the ML capacity reservation ARN when you create the endpoint.</p> </dd> <dt>Targeted</dt> <dd> <p>An endpoint uses the ML capacity reservation only when you specify its ARN when you create or update the endpoint.</p> </dd> </dl>"""
    endpoint_sharing: NotRequired[
        "capo_sagemaker.types.capacity_reservation_endpoint_sharing.CapacityReservationEndpointSharing"
    ]
    """<p>Whether one endpoint or multiple endpoints can use the ML capacity reservation. Valid values:</p> <dl> <dt>SingleEndpoint</dt> <dd> <p>Only one endpoint can use the ML capacity reservation.</p> </dd> <dt>MultipleEndpoints</dt> <dd> <p>Multiple endpoints can use the ML capacity reservation.</p> </dd> </dl>"""
    ml_reservation_arn: NotRequired[
        "capo_sagemaker.types.ml_reservation_arn.MlReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the ML capacity reservation. Specify this ARN in <code>CreateEndpointConfig</code> to use the reserved instances for an endpoint. For a new ML capacity reservation, this value is returned when the status is <code>Active</code>.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>The reason that the most recent attempt to add or remove the association failed. This value is returned only when the most recent attempt failed. After a failure to add the association, the status is <code>Inactive</code>. After a failure to remove the association, the status is <code>Active</code>.</p>"""
    associated_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when SageMaker AI started the current association. This time resets when you add the association again after it was removed or after it failed.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationEndpointsAssociation) -> dict:
    out: dict = {}
    if "ml_reservation_id" in value:
        out["MlReservationId"] = value["ml_reservation_id"]
    if "status" in value:
        import capo_sagemaker.types.capacity_reservation_opt_in_status

        out["Status"] = (
            capo_sagemaker.types.capacity_reservation_opt_in_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "match_criteria" in value:
        import capo_sagemaker.types.capacity_reservation_match_criteria

        out["MatchCriteria"] = (
            capo_sagemaker.types.capacity_reservation_match_criteria.serialize_aws_json_1_1(
                value["match_criteria"]
            )
        )
    if "endpoint_sharing" in value:
        import capo_sagemaker.types.capacity_reservation_endpoint_sharing

        out["EndpointSharing"] = (
            capo_sagemaker.types.capacity_reservation_endpoint_sharing.serialize_aws_json_1_1(
                value["endpoint_sharing"]
            )
        )
    if "ml_reservation_arn" in value:
        out["MlReservationArn"] = value["ml_reservation_arn"]
    if "failure_reason" in value:
        out["FailureReason"] = value["failure_reason"]
    if "associated_time" in value:
        import capo_sagemaker.types.timestamp

        out["AssociatedTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["associated_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CapacityReservationEndpointsAssociation:
    out: CapacityReservationEndpointsAssociation = {}  # type: ignore[typeddict-item]
    if data.get("MlReservationId") is not None:
        out["ml_reservation_id"] = data["MlReservationId"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.capacity_reservation_opt_in_status

        out["status"] = (
            capo_sagemaker.types.capacity_reservation_opt_in_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("MatchCriteria") is not None:
        import capo_sagemaker.types.capacity_reservation_match_criteria

        out["match_criteria"] = (
            capo_sagemaker.types.capacity_reservation_match_criteria.deserialize_aws_json_1_1(
                data["MatchCriteria"]
            )
        )
    if data.get("EndpointSharing") is not None:
        import capo_sagemaker.types.capacity_reservation_endpoint_sharing

        out["endpoint_sharing"] = (
            capo_sagemaker.types.capacity_reservation_endpoint_sharing.deserialize_aws_json_1_1(
                data["EndpointSharing"]
            )
        )
    if data.get("MlReservationArn") is not None:
        out["ml_reservation_arn"] = data["MlReservationArn"]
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
