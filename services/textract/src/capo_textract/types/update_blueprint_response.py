"""Generated from Smithy shape ``com.amazonaws.textract#UpdateBlueprintResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn


class UpdateBlueprintResponse(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint that was updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateBlueprintResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateBlueprintResponse:
    out: UpdateBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateBlueprintResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    return out


def deserialize_cbor(data: dict) -> UpdateBlueprintResponse:
    out: UpdateBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    return out
