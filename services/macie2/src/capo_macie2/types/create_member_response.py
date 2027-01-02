"""Generated from Smithy shape ``com.amazonaws.macie2#CreateMemberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class CreateMemberResponse(TypedDict, closed=True):
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the account that was associated with the administrator account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMemberResponse:
    out: CreateMemberResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
