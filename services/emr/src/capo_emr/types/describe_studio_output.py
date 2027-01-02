"""Generated from Smithy shape ``com.amazonaws.emr#DescribeStudioOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.studio


class DescribeStudioOutput(TypedDict, closed=True):
    studio: NotRequired["capo_emr.types.studio.Studio"]
    """<p>The Amazon EMR Studio details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStudioOutput:
    out: DescribeStudioOutput = {}  # type: ignore[typeddict-item]
    if data.get("Studio") is not None:
        import capo_emr.types.studio

        out["studio"] = capo_emr.types.studio._deserialize_aws_json_1_1(data["Studio"])
    return out
