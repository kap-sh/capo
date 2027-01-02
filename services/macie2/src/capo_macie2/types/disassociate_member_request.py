"""Generated from Smithy shape ``com.amazonaws.macie2#DisassociateMemberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class DisassociateMemberRequest(TypedDict, closed=True):
    id: "capo_macie2.types.__string.__string"
    """<p>The unique identifier for the Amazon Macie resource that the request applies to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateMemberRequest) -> dict:
    out: dict = {}
    return out
