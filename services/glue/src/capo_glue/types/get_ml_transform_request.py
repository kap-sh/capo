"""Generated from Smithy shape ``com.amazonaws.glue#GetMLTransformRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class GetMLTransformRequest(TypedDict, closed=True):
    transform_id: "capo_glue.types.hash_string.HashString"
    """<p>The unique identifier of the transform, generated at the time that the transform was created.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetMLTransformRequest) -> dict:
    out: dict = {}
    out["TransformId"] = value["transform_id"]
    return out
