"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetDimensionValuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.dimension_values_with_attributes_list
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.page_size


class GetDimensionValuesResponse(TypedDict, closed=True):
    dimension_values: "capo_cost_explorer.types.dimension_values_with_attributes_list.DimensionValuesWithAttributesList"
    """<p>The dimension values that match your request. Some dimensions are available only for a specific context.</p> <p>If you set the context to <code>COST_AND_USAGE</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>AZ - The Availability Zone. An example is <code>us-east-1a</code>.</p> </li> <li> <p>DATABASE_ENGINE - The Amazon Relational Database Service database engine. Examples are <code>Aurora MySQL</code>, <code>Aurora PostgreSQL</code>, and <code>MySQL</code>.</p> </li> <li> <p>INSTANCE_TYPE - The type of Amazon EC2 instance. An example is <code>m4.xlarge</code>.</p> </li> <li> <p>LEGAL_ENTITY_NAME - The name of the organization that sells you Amazon Web Services services, such as Amazon Web Services.</p> </li> <li> <p>LINKED_ACCOUNT - The description in the attribute map that includes the full name of the member account. The value field contains the Amazon Web Services ID of the member account.</p> </li> <li> <p>OPERATING_SYSTEM - The operating system. Examples are <code>Linux/UNIX</code>, <code>Windows (Amazon VPC)</code>, and <code>Red Hat Enterprise Linux</code>.</p> </li> <li> <p>OPERATION - The action performed. Examples include <code>RunInstance</code> and <code>CreateBucket</code>.</p> </li> <li> <p>PLATFORM - The operating system or platform of the usage. Examples are <code>Linux/UNIX</code>, <code>Windows (Amazon VPC)</code>, and <code>Red Hat Enterprise Linux</code>.</p> </li> <li> <p>PURCHASE_TYPE - The reservation type of the purchase to which this usage is related. Examples include <code>On Demand Instances</code>, <code>Standard Reserved Instances</code>, <code>Spot Instances</code>, and <code>Savings Plans</code>.</p> </li> <li> <p>SERVICE - The Amazon Web Services service such as Amazon DynamoDB.</p> </li> <li> <p>USAGE_TYPE - The type of usage. An example is DataTransfer-In-Bytes. The response for the <code>GetDimensionValues</code> operation includes a unit attribute. Examples include GB and Hrs.</p> </li> <li> <p>USAGE_TYPE_GROUP - The grouping of common usage types. An example is Amazon EC2: CloudWatch – Alarms. The response for this operation includes a unit attribute.</p> </li> <li> <p>RECORD_TYPE - The different types of charges such as RI fees, usage costs, tax refunds, and credits. Examples include <code>Usage</code>, <code>Credit</code>, <code>Tax</code>, <code>Recurring</code>, <code>Upfront</code>, and <code>Support</code>.</p> </li> <li> <p>RESOURCE_ID - The unique identifier of the resource. ResourceId is an opt-in feature that is available for the last 14 days. You can opt in by enabling resource-level data for the services that you want in Cost Management Console preferences.</p> </li> </ul> <p>If you set the context to <code>RESERVATIONS</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>AZ - The Availability Zone. An example is <code>us-east-1a</code>.</p> </li> <li> <p>INSTANCE_TYPE - The type of Amazon EC2 instance. An example is <code>m4.xlarge</code>.</p> </li> <li> <p>INSTANCE_TYPE_FAMILY - The family of the instance type. An example is <code>m5</code>.</p> </li> <li> <p>LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The <code>name</code> attribute contains the full name of the member account.</p> </li> <li> <p>PLATFORM - The platform of the reservation. For Amazon EC2, examples are <code>Linux/UNIX</code>, <code>Windows</code>, and <code>Red Hat Enterprise Linux</code>. For Amazon Relational Database Service and Amazon ElastiCache, the value is the engine, such as <code>MySQL</code> or <code>Redis</code>. These values can differ from the <code>COST_AND_USAGE</code> values, for example <code>Windows</code> instead of <code>Windows (Amazon VPC)</code>.</p> </li> <li> <p>REGION - The Amazon Web Services Region.</p> </li> <li> <p>SCOPE (Utilization only) - The scope of a Reserved Instance (RI). Values are <code>Region</code> and <code>Availability Zone</code>.</p> </li> <li> <p>SERVICE - The Amazon Web Services service of the reservation, such as Amazon Relational Database Service.</p> </li> <li> <p>TENANCY - The tenancy of the reservation. Values are <code>Shared</code> and <code>Dedicated</code>.</p> </li> </ul> <p>If you set the context to <code>SAVINGS_PLANS</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are <code>ComputeSavingsPlans</code>, <code>EC2InstanceSavingsPlans</code>, <code>SageMakerSavingsPlans</code>, and <code>DatabaseSavingsPlans</code>.</p> </li> <li> <p>PAYMENT_OPTION - Payment option for the given Savings Plans (for example, All Upfront)</p> </li> <li> <p>REGION - The Amazon Web Services Region.</p> </li> <li> <p>INSTANCE_TYPE_FAMILY - The family of instances (For example, <code>m5</code>)</p> </li> <li> <p>LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The <code>name</code> attribute contains the full name of the member account.</p> </li> <li> <p>SAVINGS_PLAN_ARN - The unique identifier for your Savings Plan</p> </li> </ul>"""
    return_size: "capo_cost_explorer.types.page_size.PageSize"
    """<p>The number of results that Amazon Web Services returned at one time.</p>"""
    total_size: "capo_cost_explorer.types.page_size.PageSize"
    """<p>The total number of search results. When you specify <code>SortBy</code>, <code>TotalSize</code> equals <code>ReturnSize</code>: the number of values that Cost Explorer returns after it applies the <code>MaxResults</code> limit, not the number of values that match the request. In the <code>COST_AND_USAGE</code> context without <code>SortBy</code>, <code>TotalSize</code> can be greater than <code>ReturnSize</code>.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token for the next set of retrievable results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDimensionValuesResponse) -> dict:
    out: dict = {}
    import capo_cost_explorer.types.dimension_values_with_attributes_list

    out["DimensionValues"] = (
        capo_cost_explorer.types.dimension_values_with_attributes_list.serialize_aws_json_1_1(
            value["dimension_values"]
        )
    )
    out["ReturnSize"] = value["return_size"]
    out["TotalSize"] = value["total_size"]
    if "next_page_token" in value:
        out["NextPageToken"] = value["next_page_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDimensionValuesResponse:
    out: GetDimensionValuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DimensionValues") is not None:
        import capo_cost_explorer.types.dimension_values_with_attributes_list

        out["dimension_values"] = (
            capo_cost_explorer.types.dimension_values_with_attributes_list.deserialize_aws_json_1_1(
                data["DimensionValues"]
            )
        )
    else:
        out["dimension_values"] = []
    if data.get("ReturnSize") is not None:
        out["return_size"] = data["ReturnSize"]
    else:
        out["return_size"] = 0
    if data.get("TotalSize") is not None:
        out["total_size"] = data["TotalSize"]
    else:
        out["total_size"] = 0
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
