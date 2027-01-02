"""Generated from Smithy shape ``com.amazonaws.rds#ReservedDBInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean
    import capo_rds.types.double
    import capo_rds.types.integer
    import capo_rds.types.recurring_charge_list
    import capo_rds.types.string
    import capo_rds.types.t_stamp


class ReservedDBInstance(TypedDict, closed=True):
    reserved_db_instance_id: NotRequired["capo_rds.types.string.String"]
    """<p>The unique identifier for the reservation.</p>"""
    reserved_db_instances_offering_id: NotRequired["capo_rds.types.string.String"]
    """<p>The offering identifier.</p>"""
    db_instance_class: NotRequired["capo_rds.types.string.String"]
    """<p>The DB instance class for the reserved DB instance.</p>"""
    start_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time the reservation started.</p>"""
    duration: NotRequired["capo_rds.types.integer.Integer"]
    """<p>The duration of the reservation in seconds.</p>"""
    fixed_price: NotRequired["capo_rds.types.double.Double"]
    """<p>The fixed price charged for this reserved DB instance.</p>"""
    usage_price: NotRequired["capo_rds.types.double.Double"]
    """<p>The hourly price charged for this reserved DB instance.</p>"""
    currency_code: NotRequired["capo_rds.types.string.String"]
    """<p>The currency code for the reserved DB instance.</p>"""
    db_instance_count: NotRequired["capo_rds.types.integer.Integer"]
    """<p>The number of reserved DB instances.</p>"""
    product_description: NotRequired["capo_rds.types.string.String"]
    """<p>The description of the reserved DB instance.</p>"""
    offering_type: NotRequired["capo_rds.types.string.String"]
    """<p>The offering type of this reserved DB instance.</p>"""
    multi_az: NotRequired["capo_rds.types.boolean.Boolean"]
    """<p>Indicates whether the reservation applies to Multi-AZ deployments.</p>"""
    state: NotRequired["capo_rds.types.string.String"]
    """<p>The state of the reserved DB instance.</p>"""
    recurring_charges: NotRequired[
        "capo_rds.types.recurring_charge_list.RecurringChargeList"
    ]
    """<p>The recurring price charged to run this reserved DB instance.</p>"""
    reserved_db_instance_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the reserved DB instance.</p>"""
    lease_id: NotRequired["capo_rds.types.string.String"]
    """<p>The unique identifier for the lease associated with the reserved DB instance.</p> <note> <p>Amazon Web Services Support might request the lease ID for an issue related to a reserved DB instance.</p> </note>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedDBInstance:
    out: ReservedDBInstance = {}  # type: ignore[typeddict-item]
    child_reserved_db_instance_id = el.find("ReservedDBInstanceId")
    if child_reserved_db_instance_id is not None:
        out["reserved_db_instance_id"] = str(child_reserved_db_instance_id.text or "")
    child_reserved_db_instances_offering_id = el.find("ReservedDBInstancesOfferingId")
    if child_reserved_db_instances_offering_id is not None:
        out["reserved_db_instances_offering_id"] = str(
            child_reserved_db_instances_offering_id.text or ""
        )
    child_db_instance_class = el.find("DBInstanceClass")
    if child_db_instance_class is not None:
        out["db_instance_class"] = str(child_db_instance_class.text or "")
    child_start_time = el.find("StartTime")
    if child_start_time is not None:
        import capo_rds.types.t_stamp

        out["start_time"] = capo_rds.types.t_stamp._deserialize_query(child_start_time)
    child_duration = el.find("Duration")
    if child_duration is not None:
        out["duration"] = int(child_duration.text or "")
    child_fixed_price = el.find("FixedPrice")
    if child_fixed_price is not None:
        out["fixed_price"] = float(child_fixed_price.text or "")
    child_usage_price = el.find("UsagePrice")
    if child_usage_price is not None:
        out["usage_price"] = float(child_usage_price.text or "")
    child_currency_code = el.find("CurrencyCode")
    if child_currency_code is not None:
        out["currency_code"] = str(child_currency_code.text or "")
    child_db_instance_count = el.find("DBInstanceCount")
    if child_db_instance_count is not None:
        out["db_instance_count"] = int(child_db_instance_count.text or "")
    child_product_description = el.find("ProductDescription")
    if child_product_description is not None:
        out["product_description"] = str(child_product_description.text or "")
    child_offering_type = el.find("OfferingType")
    if child_offering_type is not None:
        out["offering_type"] = str(child_offering_type.text or "")
    child_multi_az = el.find("MultiAZ")
    if child_multi_az is not None:
        out["multi_az"] = (child_multi_az.text or "").lower() == "true"
    child_state = el.find("State")
    if child_state is not None:
        out["state"] = str(child_state.text or "")
    child_recurring_charges = el.find("RecurringCharges")
    if child_recurring_charges is not None:
        import capo_rds.types.recurring_charge_list

        out["recurring_charges"] = (
            capo_rds.types.recurring_charge_list._deserialize_query(
                child_recurring_charges
            )
        )
    child_reserved_db_instance_arn = el.find("ReservedDBInstanceArn")
    if child_reserved_db_instance_arn is not None:
        out["reserved_db_instance_arn"] = str(child_reserved_db_instance_arn.text or "")
    child_lease_id = el.find("LeaseId")
    if child_lease_id is not None:
        out["lease_id"] = str(child_lease_id.text or "")
    return out
