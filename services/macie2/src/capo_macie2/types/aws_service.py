"""Generated from Smithy shape ``com.amazonaws.macie2#AwsService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class AwsService(TypedDict, closed=True):
    invoked_by: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the Amazon Web Service that performed the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsService:
    out: AwsService = {}  # type: ignore[typeddict-item]
    if data.get("invokedBy") is not None:
        out["invoked_by"] = data["invokedBy"]
    return out
