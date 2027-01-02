"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteEndpointAccessRequest``."""

from typing_extensions import TypedDict


class DeleteEndpointAccessRequest(TypedDict, closed=True):
    endpoint_name: "str"
    """<p>The name of the VPC endpoint to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteEndpointAccessRequest) -> dict:
    out: dict = {}
    out["endpointName"] = value["endpoint_name"]
    return out
