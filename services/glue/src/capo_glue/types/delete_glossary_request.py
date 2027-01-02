"""Generated from Smithy shape ``com.amazonaws.glue#DeleteGlossaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glossary_id


class DeleteGlossaryRequest(TypedDict, closed=True):
    identifier: "capo_glue.types.glossary_id.GlossaryId"
    """<p>The unique identifier of the glossary to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteGlossaryRequest) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    return out
