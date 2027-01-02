"""Generated from Smithy shape ``com.amazonaws.route53domains#GetOperationDetailRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.operation_id


class GetOperationDetailRequest(TypedDict, closed=True):
    operation_id: "capo_route_53_domains.types.operation_id.OperationId"
    """<p>The identifier for the operation for which you want to get the status. Route 53 returned the identifier in the response to the original request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetOperationDetailRequest) -> dict:
    out: dict = {}
    out["OperationId"] = value["operation_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetOperationDetailRequest) -> dict:
    out: dict = {}
    out["OperationId"] = value["operation_id"]
    return out
