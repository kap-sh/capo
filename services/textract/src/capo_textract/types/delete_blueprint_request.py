"""Generated from Smithy shape ``com.amazonaws.textract#DeleteBlueprintRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_version


class DeleteBlueprintRequest(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint to delete.</p>"""
    blueprint_version: NotRequired[
        "capo_textract.types.blueprint_version.BlueprintVersion"
    ]
    """<p>The version of the blueprint to delete. If omitted, the entire blueprint and all of its versions are deleted.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteBlueprintRequest) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteBlueprintRequest:
    out: DeleteBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteBlueprintRequest) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    return out


def deserialize_cbor(data: dict) -> DeleteBlueprintRequest:
    out: DeleteBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    return out
