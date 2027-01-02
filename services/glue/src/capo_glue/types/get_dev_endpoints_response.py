"""Generated from Smithy shape ``com.amazonaws.glue#GetDevEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dev_endpoint_list
    import capo_glue.types.generic_string


class GetDevEndpointsResponse(TypedDict, closed=True):
    dev_endpoints: NotRequired["capo_glue.types.dev_endpoint_list.DevEndpointList"]
    """<p>A list of <code>DevEndpoint</code> definitions.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all <code>DevEndpoint</code> definitions have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDevEndpointsResponse:
    out: GetDevEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DevEndpoints") is not None:
        import capo_glue.types.dev_endpoint_list

        out["dev_endpoints"] = (
            capo_glue.types.dev_endpoint_list._deserialize_aws_json_1_1(
                data["DevEndpoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
