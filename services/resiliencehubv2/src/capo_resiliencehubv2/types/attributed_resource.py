"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AttributedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.aws_region


class AttributedResource(TypedDict, closed=True):
    identifier: "str"
    """<p>The identifier of the resource, such as its ARN. For a VPC, this is the VPC ID.</p>"""
    resource_type: "str"
    """<p>The CloudFormation resource type of the resource, such as <code>AWS::Lambda::Function</code>.</p>"""
    aws_region: "capo_resiliencehubv2.types.aws_region.AwsRegion"
    """<p>The AWS Region of the resource.</p>"""
    name: NotRequired["str"]
    """<p>The name of the resource. The response includes this member only for the following resource types:</p> <ul> <li> <p>For an <code>AWS::AutoScaling::AutoScalingGroup</code> resource, this member contains the name of the Auto Scaling group.</p> </li> <li> <p>For an <code>AWS::EC2::Instance</code> resource, this member contains the ID of the Amazon EC2 instance.</p> </li> <li> <p>For an <code>AWS::EC2::VPC</code> resource, this member contains the ID of the VPC.</p> </li> <li> <p>For an <code>AWS::Lambda::Function</code> resource, this member contains the name of the AWS Lambda function.</p> </li> </ul>"""
    query_count: "int"
    """<p>The number of DNS queries for the dependency that are attributed to the resource over the query range.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AttributedResource) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    out["resourceType"] = value["resource_type"]
    out["awsRegion"] = value["aws_region"]
    if "name" in value:
        out["name"] = value["name"]
    out["queryCount"] = value["query_count"]
    return out


def deserialize_json(data: dict) -> AttributedResource:
    out: AttributedResource = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    if data.get("awsRegion") is not None:
        out["aws_region"] = data["awsRegion"]
    else:
        out["aws_region"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("queryCount") is not None:
        out["query_count"] = data["queryCount"]
    else:
        out["query_count"] = 0
    return out
