"""Generated from Smithy shape ``com.amazonaws.inspector2#DeleteFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.filter_arn


class DeleteFilterRequest(TypedDict, closed=True):
    arn: "capo_inspector2.types.filter_arn.FilterArn"
    """<p>The Amazon Resource Number (ARN) of the filter to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteFilterRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
