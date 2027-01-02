"""Generated from Smithy shape ``com.amazonaws.keyspaces#UpdateKeyspaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.arn


class UpdateKeyspaceResponse(TypedDict, closed=True):
    resource_arn: "capo_keyspaces.types.arn.ARN"
    """<p> The unique identifier of the keyspace in the format of an Amazon Resource Name (ARN). </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateKeyspaceResponse:
    out: UpdateKeyspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateKeyspaceResponse:
    out: UpdateKeyspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out
