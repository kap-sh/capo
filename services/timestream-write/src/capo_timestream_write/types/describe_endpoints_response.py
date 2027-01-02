"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DescribeEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.endpoints


class DescribeEndpointsResponse(TypedDict, closed=True):
    endpoints: "capo_timestream_write.types.endpoints.Endpoints"
    """<p>An <code>Endpoints</code> object is returned when a <code>DescribeEndpoints</code> request is made.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeEndpointsResponse:
    out: DescribeEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Endpoints") is not None:
        import capo_timestream_write.types.endpoints

        out["endpoints"] = (
            capo_timestream_write.types.endpoints._deserialize_aws_json_1_0(
                data["Endpoints"]
            )
        )
    else:
        out["endpoints"] = []
    return out
