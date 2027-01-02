"""Generated from Smithy shape ``com.amazonaws.glue#GlossaryTermIdOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.glossary_term_id

GlossaryTermIdOutputList: TypeAlias = list[
    "capo_glue.types.glossary_term_id.GlossaryTermId"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GlossaryTermIdOutputList:
    return [item for item in data if item is not None]
