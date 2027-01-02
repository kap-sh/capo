"""Generated from Smithy shape ``com.amazonaws.glue#Node``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_node_details
    import capo_glue.types.job_node_details
    import capo_glue.types.name_string
    import capo_glue.types.node_type
    import capo_glue.types.trigger_node_details


class Node(TypedDict, closed=True):
    type: NotRequired["capo_glue.types.node_type.NodeType"]
    """<p>The type of Glue component represented by the node.</p>"""
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the Glue component represented by the node.</p>"""
    unique_id: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The unique Id assigned to the node within the workflow.</p>"""
    trigger_details: NotRequired[
        "capo_glue.types.trigger_node_details.TriggerNodeDetails"
    ]
    """<p>Details of the Trigger when the node represents a Trigger.</p>"""
    job_details: NotRequired["capo_glue.types.job_node_details.JobNodeDetails"]
    """<p>Details of the Job when the node represents a Job.</p>"""
    crawler_details: NotRequired[
        "capo_glue.types.crawler_node_details.CrawlerNodeDetails"
    ]
    """<p>Details of the crawler when the node represents a crawler.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Node:
    out: Node = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_glue.types.node_type

        out["type"] = capo_glue.types.node_type._deserialize_aws_json_1_1(data["Type"])
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("UniqueId") is not None:
        out["unique_id"] = data["UniqueId"]
    if data.get("TriggerDetails") is not None:
        import capo_glue.types.trigger_node_details

        out["trigger_details"] = (
            capo_glue.types.trigger_node_details._deserialize_aws_json_1_1(
                data["TriggerDetails"]
            )
        )
    if data.get("JobDetails") is not None:
        import capo_glue.types.job_node_details

        out["job_details"] = capo_glue.types.job_node_details._deserialize_aws_json_1_1(
            data["JobDetails"]
        )
    if data.get("CrawlerDetails") is not None:
        import capo_glue.types.crawler_node_details

        out["crawler_details"] = (
            capo_glue.types.crawler_node_details._deserialize_aws_json_1_1(
                data["CrawlerDetails"]
            )
        )
    return out
