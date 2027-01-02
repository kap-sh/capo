"""Generated from Smithy shape ``com.amazonaws.emr#InstanceTypeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.configuration_list
    import capo_emr.types.ebs_configuration
    import capo_emr.types.instance_type
    import capo_emr.types.non_negative_double
    import capo_emr.types.whole_number
    import capo_emr.types.xml_string_max_len256


class InstanceTypeConfig(TypedDict, closed=True):
    instance_type: NotRequired["capo_emr.types.instance_type.InstanceType"]
    """<p>An Amazon EC2 instance type, such as <code>m3.xlarge</code>. </p>"""
    weighted_capacity: NotRequired["capo_emr.types.whole_number.WholeNumber"]
    """<p>The number of units that a provisioned instance of this type provides toward fulfilling the target capacities defined in <a>InstanceFleetConfig</a>. This value is 1 for a master instance fleet, and must be 1 or greater for core and task instance fleets. Defaults to 1 if not specified. </p>"""
    bid_price: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The bid price for each Amazon EC2 Spot Instance type as defined by <code>InstanceType</code>. Expressed in USD. If neither <code>BidPrice</code> nor <code>BidPriceAsPercentageOfOnDemandPrice</code> is provided, <code>BidPriceAsPercentageOfOnDemandPrice</code> defaults to 100%. </p>"""
    bid_price_as_percentage_of_on_demand_price: NotRequired[
        "capo_emr.types.non_negative_double.NonNegativeDouble"
    ]
    """<p>The bid price, as a percentage of On-Demand price, for each Amazon EC2 Spot Instance as defined by <code>InstanceType</code>. Expressed as a number (for example, 20 specifies 20%). If neither <code>BidPrice</code> nor <code>BidPriceAsPercentageOfOnDemandPrice</code> is provided, <code>BidPriceAsPercentageOfOnDemandPrice</code> defaults to 100%.</p>"""
    ebs_configuration: NotRequired["capo_emr.types.ebs_configuration.EbsConfiguration"]
    """<p>The configuration of Amazon Elastic Block Store (Amazon EBS) attached to each instance as defined by <code>InstanceType</code>. </p>"""
    configurations: NotRequired["capo_emr.types.configuration_list.ConfigurationList"]
    """<p>A configuration classification that applies when provisioning cluster instances, which can include configurations for applications and software that run on the cluster.</p>"""
    custom_ami_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The custom AMI ID to use for the instance type.</p>"""
    priority: NotRequired["capo_emr.types.non_negative_double.NonNegativeDouble"]
    """<p>The priority at which Amazon EMR launches the Amazon EC2 instances with this instance type. Priority starts at 0, which is the highest priority. Amazon EMR considers the highest priority first.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceTypeConfig) -> dict:
    out: dict = {}
    if "instance_type" in value:
        out["InstanceType"] = value["instance_type"]
    if "weighted_capacity" in value:
        out["WeightedCapacity"] = value["weighted_capacity"]
    if "bid_price" in value:
        out["BidPrice"] = value["bid_price"]
    if "bid_price_as_percentage_of_on_demand_price" in value:
        out["BidPriceAsPercentageOfOnDemandPrice"] = (
            "NaN"
            if value["bid_price_as_percentage_of_on_demand_price"]
            != value["bid_price_as_percentage_of_on_demand_price"]
            else "Infinity"
            if value["bid_price_as_percentage_of_on_demand_price"] == float("inf")
            else "-Infinity"
            if value["bid_price_as_percentage_of_on_demand_price"] == float("-inf")
            else value["bid_price_as_percentage_of_on_demand_price"]
        )
    if "ebs_configuration" in value:
        import capo_emr.types.ebs_configuration

        out["EbsConfiguration"] = (
            capo_emr.types.ebs_configuration._serialize_aws_json_1_1(
                value["ebs_configuration"]
            )
        )
    if "configurations" in value:
        import capo_emr.types.configuration_list

        out["Configurations"] = (
            capo_emr.types.configuration_list._serialize_aws_json_1_1(
                value["configurations"]
            )
        )
    if "custom_ami_id" in value:
        out["CustomAmiId"] = value["custom_ami_id"]
    if "priority" in value:
        out["Priority"] = (
            "NaN"
            if value["priority"] != value["priority"]
            else "Infinity"
            if value["priority"] == float("inf")
            else "-Infinity"
            if value["priority"] == float("-inf")
            else value["priority"]
        )
    return out
