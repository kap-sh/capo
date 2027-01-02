"""Generated from Smithy shape ``com.amazonaws.clouddirectory#DisableDirectoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class DisableDirectoryRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The ARN of the directory to disable.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisableDirectoryRequest) -> dict:
    out: dict = {}
    return out
