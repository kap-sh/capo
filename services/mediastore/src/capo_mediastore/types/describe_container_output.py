"""Generated from Smithy shape ``com.amazonaws.mediastore#DescribeContainerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container


class DescribeContainerOutput(TypedDict, closed=True):
    container: NotRequired["capo_mediastore.types.container.Container"]
    """<p>The name of the queried container.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeContainerOutput:
    out: DescribeContainerOutput = {}  # type: ignore[typeddict-item]
    if data.get("Container") is not None:
        import capo_mediastore.types.container

        out["container"] = capo_mediastore.types.container._deserialize_aws_json_1_1(
            data["Container"]
        )
    return out
