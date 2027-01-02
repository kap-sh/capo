"""Generated from Smithy shape ``com.amazonaws.fms#GetResourceSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_fms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_fms.types.resource_arn
    import capo_fms.types.resource_set


class GetResourceSetResponse(TypedDict, closed=True):
    resource_set: "capo_fms.types.resource_set.ResourceSet"
    """<p>Information about the specified resource set.</p>"""
    resource_set_arn: "capo_fms.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource set.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResourceSetResponse:
    out: GetResourceSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSet") is not None:
        import capo_fms.types.resource_set

        out["resource_set"] = capo_fms.types.resource_set._deserialize_aws_json_1_1(
            data["ResourceSet"]
        )
    else:
        raise DeserializationError("GetResourceSetResponse.resource_set required")
    if data.get("ResourceSetArn") is not None:
        out["resource_set_arn"] = data["ResourceSetArn"]
    else:
        out["resource_set_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetResourceSetResponse:
    out: GetResourceSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSet") is not None:
        import capo_fms.types.resource_set

        out["resource_set"] = capo_fms.types.resource_set._deserialize_cbor(
            data["ResourceSet"]
        )
    else:
        raise DeserializationError("GetResourceSetResponse.resource_set required")
    if data.get("ResourceSetArn") is not None:
        out["resource_set_arn"] = data["ResourceSetArn"]
    else:
        out["resource_set_arn"] = ""
    return out
