"""Generated from Smithy shape ``com.amazonaws.sagemaker#VertexSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string2048


class VertexSource(TypedDict, closed=True):
    source_uri: NotRequired["capo_sagemaker.types.string2048.String2048"]
    """<p>The URI of the source of the lineage entity. For a trial component, this is the ARN of the job that created it.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: VertexSource) -> dict:
    out: dict = {}
    if "source_uri" in value:
        out["SourceUri"] = value["source_uri"]
    return out


def deserialize_aws_json_1_1(data: dict) -> VertexSource:
    out: VertexSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceUri") is not None:
        out["source_uri"] = data["SourceUri"]
    return out
