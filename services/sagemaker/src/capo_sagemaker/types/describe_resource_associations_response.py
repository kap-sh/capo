"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeResourceAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_arn
    import capo_sagemaker.types.capacity_reservation_resource_associations
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sage_maker_capacity_reservation_id


class DescribeResourceAssociationsResponse(TypedDict, closed=True):
    sm_capacity_reservation_arn: NotRequired[
        "capo_sagemaker.types.capacity_reservation_arn.CapacityReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation.</p>"""
    sm_capacity_reservation_id: NotRequired[
        "capo_sagemaker.types.sage_maker_capacity_reservation_id.SageMakerCapacityReservationId"
    ]
    """<p>The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with <code>smcr-</code>.</p>"""
    resource_associations: NotRequired[
        "capo_sagemaker.types.capacity_reservation_resource_associations.CapacityReservationResourceAssociations"
    ]
    """<p>The associations between resources in your account and the SageMaker Capacity Reservation. The list is empty when your account has no associations with the reservation.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeResourceAssociationsResponse) -> dict:
    out: dict = {}
    if "sm_capacity_reservation_arn" in value:
        out["SMCapacityReservationArn"] = value["sm_capacity_reservation_arn"]
    if "sm_capacity_reservation_id" in value:
        out["SMCapacityReservationId"] = value["sm_capacity_reservation_id"]
    if "resource_associations" in value:
        import capo_sagemaker.types.capacity_reservation_resource_associations

        out["ResourceAssociations"] = (
            capo_sagemaker.types.capacity_reservation_resource_associations.serialize_aws_json_1_1(
                value["resource_associations"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeResourceAssociationsResponse:
    out: DescribeResourceAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SMCapacityReservationArn") is not None:
        out["sm_capacity_reservation_arn"] = data["SMCapacityReservationArn"]
    if data.get("SMCapacityReservationId") is not None:
        out["sm_capacity_reservation_id"] = data["SMCapacityReservationId"]
    if data.get("ResourceAssociations") is not None:
        import capo_sagemaker.types.capacity_reservation_resource_associations

        out["resource_associations"] = (
            capo_sagemaker.types.capacity_reservation_resource_associations.deserialize_aws_json_1_1(
                data["ResourceAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
