"""Generated from Smithy shape ``com.amazonaws.polly#ListLexiconsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.next_token


class ListLexiconsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_polly.types.next_token.NextToken"]
    """<p>An opaque pagination token returned from previous <code>ListLexicons</code> operation. If present, indicates where to continue the list of lexicons.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListLexiconsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLexiconsInput:
    out: ListLexiconsInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
