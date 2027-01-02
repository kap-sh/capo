"""Generated from Smithy shape ``com.amazonaws.glue#GetPartitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.partition


class GetPartitionResponse(TypedDict, closed=True):
    partition: NotRequired["capo_glue.types.partition.Partition"]
    """<p>The requested information, in the form of a <code>Partition</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPartitionResponse:
    out: GetPartitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Partition") is not None:
        import capo_glue.types.partition

        out["partition"] = capo_glue.types.partition._deserialize_aws_json_1_1(
            data["Partition"]
        )
    return out
