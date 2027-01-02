"""Generated from Smithy shape ``com.amazonaws.clouddirectory#GetDirectoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.directory_arn


class GetDirectoryRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.directory_arn.DirectoryArn"
    """<p>The ARN of the directory.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDirectoryRequest) -> dict:
    out: dict = {}
    return out
