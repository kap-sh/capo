"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningCheckScenario``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_logic_statement_list


class AutomatedReasoningCheckScenario(TypedDict, closed=True):
    statements: NotRequired[
        "capo_bedrock.types.automated_reasoning_logic_statement_list.AutomatedReasoningLogicStatementList"
    ]
    """<p>List of logical assignments and statements that define this scenario.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningCheckScenario:
    out: AutomatedReasoningCheckScenario = {}  # type: ignore[typeddict-item]
    if data.get("statements") is not None:
        import capo_bedrock.types.automated_reasoning_logic_statement_list

        out["statements"] = (
            capo_bedrock.types.automated_reasoning_logic_statement_list._deserialize_json(
                data["statements"]
            )
        )
    return out


def _redact_sensitive(value: AutomatedReasoningCheckScenario) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "statements" in value:
        import capo_bedrock.types.automated_reasoning_logic_statement_list

        out["statements"] = (
            capo_bedrock.types.automated_reasoning_logic_statement_list._redact_sensitive(
                value["statements"]
            )
        )
    return out
