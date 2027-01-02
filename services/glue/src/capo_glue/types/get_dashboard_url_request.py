"""Generated from Smithy shape ``com.amazonaws.glue#GetDashboardUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_type
    import capo_glue.types.name_string
    import capo_glue.types.orchestration_name_string


class GetDashboardUrlRequest(TypedDict, closed=True):
    resource_id: "capo_glue.types.name_string.NameString"
    """<p>The unique identifier of the resource for which to retrieve the dashboard URL.</p>"""
    resource_type: "capo_glue.types.glue_resource_type.GlueResourceType"
    """<p>The type of the resource. Valid values are <code>SESSION</code> and <code>JOB</code>.</p>"""
    request_origin: NotRequired[
        "capo_glue.types.orchestration_name_string.OrchestrationNameString"
    ]
    """<p>The origin of the request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDashboardUrlRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_glue.types.glue_resource_type

    out["ResourceType"] = capo_glue.types.glue_resource_type._serialize_aws_json_1_1(
        value["resource_type"]
    )
    if "request_origin" in value:
        out["RequestOrigin"] = value["request_origin"]
    return out
