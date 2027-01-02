"""Generated from Smithy shape ``com.amazonaws.s3vectors#CreateIndexOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.index_arn


class CreateIndexOutput(TypedDict, closed=True):
    index_arn: NotRequired["capo_s3vectors.types.index_arn.IndexArn"]
    """<p>The Amazon Resource Name (ARN) of the newly created vector index.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIndexOutput:
    out: CreateIndexOutput = {}  # type: ignore[typeddict-item]
    if data.get("indexArn") is not None:
        out["index_arn"] = data["indexArn"]
    return out
