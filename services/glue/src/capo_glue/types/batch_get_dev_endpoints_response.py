"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetDevEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dev_endpoint_list
    import capo_glue.types.dev_endpoint_names


class BatchGetDevEndpointsResponse(TypedDict, closed=True):
    dev_endpoints: NotRequired["capo_glue.types.dev_endpoint_list.DevEndpointList"]
    """<p>A list of <code>DevEndpoint</code> definitions.</p>"""
    dev_endpoints_not_found: NotRequired[
        "capo_glue.types.dev_endpoint_names.DevEndpointNames"
    ]
    """<p>A list of <code>DevEndpoints</code> not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetDevEndpointsResponse:
    out: BatchGetDevEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DevEndpoints") is not None:
        import capo_glue.types.dev_endpoint_list

        out["dev_endpoints"] = (
            capo_glue.types.dev_endpoint_list._deserialize_aws_json_1_1(
                data["DevEndpoints"]
            )
        )
    if data.get("DevEndpointsNotFound") is not None:
        import capo_glue.types.dev_endpoint_names

        out["dev_endpoints_not_found"] = (
            capo_glue.types.dev_endpoint_names._deserialize_aws_json_1_1(
                data["DevEndpointsNotFound"]
            )
        )
    return out
