"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BedrockKnowledgeStoreExactResponseFields``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.answer_field


class BedrockKnowledgeStoreExactResponseFields(TypedDict, closed=True):
    answer_field: NotRequired["capo_lex_models_v2.types.answer_field.AnswerField"]
    """<p>The answer field used for an exact response from Bedrock Knowledge Store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BedrockKnowledgeStoreExactResponseFields) -> dict:
    out: dict = {}
    if "answer_field" in value:
        out["answerField"] = value["answer_field"]
    return out


def _deserialize_json(data: dict) -> BedrockKnowledgeStoreExactResponseFields:
    out: BedrockKnowledgeStoreExactResponseFields = {}  # type: ignore[typeddict-item]
    if data.get("answerField") is not None:
        out["answer_field"] = data["answerField"]
    return out
