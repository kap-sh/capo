"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteEndpointAccessResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.endpoint_access


class DeleteEndpointAccessResponse(TypedDict, closed=True):
    endpoint: NotRequired[
        "capo_redshift_serverless.types.endpoint_access.EndpointAccess"
    ]
    """<p>The deleted VPC endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteEndpointAccessResponse:
    out: DeleteEndpointAccessResponse = {}  # type: ignore[typeddict-item]
    if data.get("endpoint") is not None:
        import capo_redshift_serverless.types.endpoint_access

        out["endpoint"] = (
            capo_redshift_serverless.types.endpoint_access._deserialize_aws_json_1_1(
                data["endpoint"]
            )
        )
    return out
