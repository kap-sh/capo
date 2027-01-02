"""Generated from Smithy shape ``com.amazonaws.workmailmessageflow#RawMessageContent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmailmessageflow.types.s3_reference


class RawMessageContent(TypedDict, closed=True):
    s3_reference: "capo_workmailmessageflow.types.s3_reference.S3Reference"
    """<p>The S3 reference of an email message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RawMessageContent) -> dict:
    out: dict = {}
    import capo_workmailmessageflow.types.s3_reference

    out["s3Reference"] = capo_workmailmessageflow.types.s3_reference._serialize_json(
        value["s3_reference"]
    )
    return out
