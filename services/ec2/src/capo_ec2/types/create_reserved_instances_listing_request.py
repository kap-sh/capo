"""Generated from Smithy shape ``com.amazonaws.ec2#CreateReservedInstancesListingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.price_schedule_specification_list
    import capo_ec2.types.reservation_id
    import capo_ec2.types.string


class CreateReservedInstancesListingRequest(TypedDict, closed=True):
    reserved_instances_id: NotRequired["capo_ec2.types.reservation_id.ReservationId"]
    """<p>The ID of the active Standard Reserved Instance.</p>"""
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances that are a part of a Reserved Instance account to be listed in the Reserved Instance Marketplace. This number should be less than or equal to the instance count associated with the Reserved Instance ID specified in this call.</p>"""
    price_schedules: NotRequired[
        "capo_ec2.types.price_schedule_specification_list.PriceScheduleSpecificationList"
    ]
    """<p>A list specifying the price of the Standard Reserved Instance for each month remaining in the Reserved Instance term.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier you provide to ensure idempotency of your listings. This helps avoid duplicate listings. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring Idempotency</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateReservedInstancesListingRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_instances_id" in value:
        pairs.append(
            (f"{key_prefix}ReservedInstancesId", str(value["reserved_instances_id"]))
        )
    if "instance_count" in value:
        pairs.append((f"{key_prefix}InstanceCount", str(value["instance_count"])))
    if "price_schedules" in value:
        import capo_ec2.types.price_schedule_specification_list

        capo_ec2.types.price_schedule_specification_list._serialize_ec2_query(
            value["price_schedules"], pairs, f"{key_prefix}PriceSchedules"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
