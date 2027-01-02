"""Generated from Smithy shape ``com.amazonaws.s3outposts#CreateEndpointResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3outposts.types.endpoint_arn


class CreateEndpointResult(TypedDict, closed=True):
    endpoint_arn: NotRequired["capo_s3outposts.types.endpoint_arn.EndpointArn"]
    """<p>The Amazon Resource Name (ARN) of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEndpointResult:
    out: CreateEndpointResult = {}  # type: ignore[typeddict-item]
    if data.get("EndpointArn") is not None:
        out["endpoint_arn"] = data["EndpointArn"]
    return out
