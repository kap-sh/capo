"""Generated from Smithy shape ``com.amazonaws.textract#BlueprintItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_version


class BlueprintItem(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint.</p>"""
    blueprint_version: NotRequired[
        "capo_textract.types.blueprint_version.BlueprintVersion"
    ]
    """<p>The version of the blueprint. If omitted, the latest version is used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BlueprintItem) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> BlueprintItem:
    out: BlueprintItem = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BlueprintItem) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    return out


def _deserialize_cbor(data: dict) -> BlueprintItem:
    out: BlueprintItem = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    return out
