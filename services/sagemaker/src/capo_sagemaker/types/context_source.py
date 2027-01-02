"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContextSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.source_uri
    import capo_sagemaker.types.string256


class ContextSource(TypedDict, closed=True):
    source_uri: NotRequired["capo_sagemaker.types.source_uri.SourceUri"]
    """<p>The URI of the source.</p>"""
    source_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The type of the source.</p>"""
    source_id: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The ID of the source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContextSource) -> dict:
    out: dict = {}
    if "source_uri" in value:
        out["SourceUri"] = value["source_uri"]
    if "source_type" in value:
        out["SourceType"] = value["source_type"]
    if "source_id" in value:
        out["SourceId"] = value["source_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ContextSource:
    out: ContextSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceUri") is not None:
        out["source_uri"] = data["SourceUri"]
    if data.get("SourceType") is not None:
        out["source_type"] = data["SourceType"]
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    return out
