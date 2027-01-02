"""Generated from Smithy shape ``com.amazonaws.bedrock#GetImportedModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.imported_model_identifier


class GetImportedModelRequest(TypedDict, closed=True):
    model_identifier: (
        "capo_bedrock.types.imported_model_identifier.ImportedModelIdentifier"
    )
    """<p>Name or Amazon Resource Name (ARN) of the imported model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetImportedModelRequest) -> dict:
    out: dict = {}
    return out
