"""Generated from Smithy shape ``com.amazonaws.connect#ProblemDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.problem_message_string


class ProblemDetail(TypedDict, closed=True):
    message: NotRequired[
        "capo_connect.types.problem_message_string.ProblemMessageString"
    ]
    """<p>The problem detail's message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProblemDetail:
    out: ProblemDetail = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
