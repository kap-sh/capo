"""Generated from Smithy shape ``com.amazonaws.sagemaker#UltraServerInfo``."""

from typing_extensions import NotRequired, TypedDict


class UltraServerInfo(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique identifier of the UltraServer.</p>"""
    type: NotRequired["str"]
    """<p>The type of the UltraServer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UltraServerInfo:
    out: UltraServerInfo = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
