"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GetTestExecutionArtifactsUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id


class GetTestExecutionArtifactsUrlRequest(TypedDict, closed=True):
    test_execution_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the completed test execution.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTestExecutionArtifactsUrlRequest) -> dict:
    out: dict = {}
    return out
