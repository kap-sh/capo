"""Generated from Smithy shape ``com.amazonaws.textract#CreateBlueprintVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_version


class CreateBlueprintVersionResponse(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint.</p>"""
    blueprint_version: "capo_textract.types.blueprint_version.BlueprintVersion"
    """<p>The version of the blueprint that was created.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateBlueprintVersionResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    out["BlueprintVersion"] = value["blueprint_version"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateBlueprintVersionResponse:
    out: CreateBlueprintVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    else:
        out["blueprint_version"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateBlueprintVersionResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    out["BlueprintVersion"] = value["blueprint_version"]
    return out


def deserialize_cbor(data: dict) -> CreateBlueprintVersionResponse:
    out: CreateBlueprintVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    else:
        out["blueprint_version"] = ""
    return out
