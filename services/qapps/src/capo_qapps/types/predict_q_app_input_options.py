"""Generated from Smithy shape ``com.amazonaws.qapps#PredictQAppInputOptions``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qapps.errors import SerializationError
from capo_qapps.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qapps.types.message_list


class PredictQAppInputOptionsConversationMember(TypedDict, closed=True):
    conversation: "capo_qapps.types.message_list.MessageList"


class PredictQAppInputOptionsProblemStatementMember(TypedDict, closed=True):
    problemStatement: "str"


PredictQAppInputOptions: TypeAlias = (
    PredictQAppInputOptionsConversationMember
    | PredictQAppInputOptionsProblemStatementMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PredictQAppInputOptions) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PredictQAppInputOptions: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "conversation" in value:
        import capo_qapps.types.message_list

        return {
            "conversation": capo_qapps.types.message_list._serialize_json(
                value["conversation"]
            )
        }
    elif "problemStatement" in value:
        return {"problemStatement": value["problemStatement"]}
    else:
        raise SerializationError("PredictQAppInputOptions: no variant present")
