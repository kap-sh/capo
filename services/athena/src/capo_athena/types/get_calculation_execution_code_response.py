"""Generated from Smithy shape ``com.amazonaws.athena#GetCalculationExecutionCodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.code_block


class GetCalculationExecutionCodeResponse(TypedDict, closed=True):
    code_block: NotRequired["capo_athena.types.code_block.CodeBlock"]
    """<p>The unencrypted code that was executed for the calculation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCalculationExecutionCodeResponse:
    out: GetCalculationExecutionCodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeBlock") is not None:
        out["code_block"] = data["CodeBlock"]
    return out
