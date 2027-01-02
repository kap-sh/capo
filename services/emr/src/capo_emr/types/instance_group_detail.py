"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date
    import capo_emr.types.instance_group_state
    import capo_emr.types.instance_role_type
    import capo_emr.types.instance_type
    import capo_emr.types.integer
    import capo_emr.types.market_type
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256


class InstanceGroupDetail(TypedDict, closed=True):
    instance_group_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>Unique identifier for the instance group.</p>"""
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>Friendly name for the instance group.</p>"""
    market: NotRequired["capo_emr.types.market_type.MarketType"]
    """<p>Market type of the Amazon EC2 instances used to create a cluster node.</p>"""
    instance_role: NotRequired["capo_emr.types.instance_role_type.InstanceRoleType"]
    """<p>Instance group role in the cluster</p>"""
    bid_price: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The bid price for each Amazon EC2 Spot Instance type as defined by <code>InstanceType</code>. Expressed in USD. If neither <code>BidPrice</code> nor <code>BidPriceAsPercentageOfOnDemandPrice</code> is provided, <code>BidPriceAsPercentageOfOnDemandPrice</code> defaults to 100%.</p>"""
    instance_type: NotRequired["capo_emr.types.instance_type.InstanceType"]
    """<p>Amazon EC2 instance type.</p>"""
    instance_request_count: NotRequired["capo_emr.types.integer.Integer"]
    """<p>Target number of instances to run in the instance group.</p>"""
    instance_running_count: NotRequired["capo_emr.types.integer.Integer"]
    """<p>Actual count of running instances.</p>"""
    state: NotRequired["capo_emr.types.instance_group_state.InstanceGroupState"]
    """<p>State of instance group. The following values are no longer supported: STARTING, TERMINATED, and FAILED.</p>"""
    last_state_change_reason: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>Details regarding the state of the instance group.</p>"""
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date/time the instance group was created.</p>"""
    start_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date/time the instance group was started.</p>"""
    ready_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date/time the instance group was available to the cluster.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date/time the instance group was terminated.</p>"""
    custom_ami_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The custom AMI ID to use for the provisioned instance group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupDetail:
    out: InstanceGroupDetail = {}  # type: ignore[typeddict-item]
    if data.get("InstanceGroupId") is not None:
        out["instance_group_id"] = data["InstanceGroupId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Market") is not None:
        import capo_emr.types.market_type

        out["market"] = capo_emr.types.market_type._deserialize_aws_json_1_1(
            data["Market"]
        )
    if data.get("InstanceRole") is not None:
        import capo_emr.types.instance_role_type

        out["instance_role"] = (
            capo_emr.types.instance_role_type._deserialize_aws_json_1_1(
                data["InstanceRole"]
            )
        )
    if data.get("BidPrice") is not None:
        out["bid_price"] = data["BidPrice"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("InstanceRequestCount") is not None:
        out["instance_request_count"] = data["InstanceRequestCount"]
    if data.get("InstanceRunningCount") is not None:
        out["instance_running_count"] = data["InstanceRunningCount"]
    if data.get("State") is not None:
        import capo_emr.types.instance_group_state

        out["state"] = capo_emr.types.instance_group_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("LastStateChangeReason") is not None:
        out["last_state_change_reason"] = data["LastStateChangeReason"]
    if data.get("CreationDateTime") is not None:
        import capo_emr.types.date

        out["creation_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationDateTime"]
        )
    if data.get("StartDateTime") is not None:
        import capo_emr.types.date

        out["start_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["StartDateTime"]
        )
    if data.get("ReadyDateTime") is not None:
        import capo_emr.types.date

        out["ready_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["ReadyDateTime"]
        )
    if data.get("EndDateTime") is not None:
        import capo_emr.types.date

        out["end_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["EndDateTime"]
        )
    if data.get("CustomAmiId") is not None:
        out["custom_ami_id"] = data["CustomAmiId"]
    return out
