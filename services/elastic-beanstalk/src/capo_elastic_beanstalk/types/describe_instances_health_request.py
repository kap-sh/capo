"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeInstancesHealthRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_id
    import capo_elastic_beanstalk.types.environment_name
    import capo_elastic_beanstalk.types.instances_health_attributes
    import capo_elastic_beanstalk.types.next_token


class DescribeInstancesHealthRequest(TypedDict, closed=True):
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>Specify the Elastic Beanstalk environment by name.</p>"""
    environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>Specify the Elastic Beanstalk environment by ID.</p>"""
    attribute_names: NotRequired[
        "capo_elastic_beanstalk.types.instances_health_attributes.InstancesHealthAttributes"
    ]
    """<p>Specifies the response elements you wish to receive. To retrieve all attributes, set to <code>All</code>. If no attribute names are specified, returns a list of instances.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.next_token.NextToken"]
    """<p>Specify the pagination token returned by a previous call.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeInstancesHealthRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    if "attribute_names" in value:
        import capo_elastic_beanstalk.types.instances_health_attributes

        capo_elastic_beanstalk.types.instances_health_attributes._serialize_query(
            value["attribute_names"], pairs, f"{key_prefix}AttributeNames"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
