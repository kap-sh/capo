"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BedrockConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class BedrockConfiguration(TypedDict, closed=True):
    region_name: "str"
    """<p>The AWS Region of the resource.</p>"""
    model_id: NotRequired["str"]
    """<p>The ID of the Amazon Bedrock model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BedrockConfiguration) -> dict:
    out: dict = {}
    out["RegionName"] = value["region_name"]
    if "model_id" in value:
        out["ModelId"] = value["model_id"]
    return out


def _deserialize_json(data: dict) -> BedrockConfiguration:
    out: BedrockConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    else:
        out["region_name"] = ""
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    return out
