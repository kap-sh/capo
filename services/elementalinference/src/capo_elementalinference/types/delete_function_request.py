"""Generated from Smithy shape ``com.amazonaws.elementalinference#DeleteFunctionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.function_id


class DeleteFunctionRequest(TypedDict, closed=True):
    id: "capo_elementalinference.types.function_id.FunctionId"
    """<p>The ID of the function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteFunctionRequest) -> dict:
    out: dict = {}
    return out
