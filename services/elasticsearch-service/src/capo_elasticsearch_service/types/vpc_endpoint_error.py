"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpointError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.string
    import capo_elasticsearch_service.types.vpc_endpoint_error_code
    import capo_elasticsearch_service.types.vpc_endpoint_id


class VpcEndpointError(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId"
    ]
    """<p>The unique identifier of the endpoint. </p>"""
    error_code: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_error_code.VpcEndpointErrorCode"
    ]
    """<p>The code associated with the error.</p>"""
    error_message: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>A message describing the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcEndpointError:
    out: VpcEndpointError = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    if data.get("ErrorCode") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint_error_code

        out["error_code"] = (
            capo_elasticsearch_service.types.vpc_endpoint_error_code._deserialize_json(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
