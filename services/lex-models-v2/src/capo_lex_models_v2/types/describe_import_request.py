"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeImportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id


class DescribeImportRequest(TypedDict, closed=True):
    import_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the import to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeImportRequest) -> dict:
    out: dict = {}
    return out
