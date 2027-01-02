"""Generated from Smithy shape ``com.amazonaws.connect#UpdateMetricMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.metric_description
    import capo_connect.types.metric_id
    import capo_connect.types.metric_name


class UpdateMetricMetadataRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    metric_id: "capo_connect.types.metric_id.MetricId"
    """<p>The identifier of the metric to update. Add the <code>$SAVED</code> qualifier to update the saved version of the metric. Add the <code>$LATEST</code> qualifier or omit a qualifier to update the published version.</p>"""
    name: NotRequired["capo_connect.types.metric_name.MetricName"]
    """<p>The updated name of the metric.</p>"""
    description: NotRequired["capo_connect.types.metric_description.MetricDescription"]
    """<p>The updated description of the metric.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMetricMetadataRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out
