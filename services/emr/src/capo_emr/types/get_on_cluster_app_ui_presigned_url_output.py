"""Generated from Smithy shape ``com.amazonaws.emr#GetOnClusterAppUIPresignedURLOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.xml_string


class GetOnClusterAppUIPresignedURLOutput(TypedDict, closed=True):
    presigned_url_ready: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>Used to determine if the presigned URL is ready.</p>"""
    presigned_url: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The cluster's generated presigned URL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetOnClusterAppUIPresignedURLOutput:
    out: GetOnClusterAppUIPresignedURLOutput = {}  # type: ignore[typeddict-item]
    if data.get("PresignedURLReady") is not None:
        out["presigned_url_ready"] = data["PresignedURLReady"]
    if data.get("PresignedURL") is not None:
        out["presigned_url"] = data["PresignedURL"]
    return out
