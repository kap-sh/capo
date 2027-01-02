"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeTestSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id


class DescribeTestSetRequest(TypedDict, closed=True):
    test_set_id: "capo_lex_models_v2.types.id.Id"
    """<p>The test set Id for the test set request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeTestSetRequest) -> dict:
    out: dict = {}
    return out
