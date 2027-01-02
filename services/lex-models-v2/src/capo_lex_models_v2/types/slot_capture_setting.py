"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotCaptureSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conditional_specification
    import capo_lex_models_v2.types.dialog_code_hook_invocation_setting
    import capo_lex_models_v2.types.dialog_state
    import capo_lex_models_v2.types.elicitation_code_hook_invocation_setting
    import capo_lex_models_v2.types.response_specification


class SlotCaptureSetting(TypedDict, closed=True):
    capture_response: NotRequired[
        "capo_lex_models_v2.types.response_specification.ResponseSpecification"
    ]
    capture_next_step: NotRequired["capo_lex_models_v2.types.dialog_state.DialogState"]
    """<p>Specifies the next step that the bot runs when the slot value is captured before the code hook times out.</p>"""
    capture_conditional: NotRequired[
        "capo_lex_models_v2.types.conditional_specification.ConditionalSpecification"
    ]
    """<p>A list of conditional branches to evaluate after the slot value is captured.</p>"""
    failure_response: NotRequired[
        "capo_lex_models_v2.types.response_specification.ResponseSpecification"
    ]
    failure_next_step: NotRequired["capo_lex_models_v2.types.dialog_state.DialogState"]
    """<p>Specifies the next step that the bot runs when the slot value code is not recognized.</p>"""
    failure_conditional: NotRequired[
        "capo_lex_models_v2.types.conditional_specification.ConditionalSpecification"
    ]
    """<p>A list of conditional branches to evaluate when the slot value isn't captured.</p>"""
    code_hook: NotRequired[
        "capo_lex_models_v2.types.dialog_code_hook_invocation_setting.DialogCodeHookInvocationSetting"
    ]
    """<p>Code hook called after Amazon Lex successfully captures a slot value.</p>"""
    elicitation_code_hook: NotRequired[
        "capo_lex_models_v2.types.elicitation_code_hook_invocation_setting.ElicitationCodeHookInvocationSetting"
    ]
    """<p>Code hook called when Amazon Lex doesn't capture a slot value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SlotCaptureSetting) -> dict:
    out: dict = {}
    if "capture_response" in value:
        import capo_lex_models_v2.types.response_specification

        out["captureResponse"] = (
            capo_lex_models_v2.types.response_specification._serialize_json(
                value["capture_response"]
            )
        )
    if "capture_next_step" in value:
        import capo_lex_models_v2.types.dialog_state

        out["captureNextStep"] = capo_lex_models_v2.types.dialog_state._serialize_json(
            value["capture_next_step"]
        )
    if "capture_conditional" in value:
        import capo_lex_models_v2.types.conditional_specification

        out["captureConditional"] = (
            capo_lex_models_v2.types.conditional_specification._serialize_json(
                value["capture_conditional"]
            )
        )
    if "failure_response" in value:
        import capo_lex_models_v2.types.response_specification

        out["failureResponse"] = (
            capo_lex_models_v2.types.response_specification._serialize_json(
                value["failure_response"]
            )
        )
    if "failure_next_step" in value:
        import capo_lex_models_v2.types.dialog_state

        out["failureNextStep"] = capo_lex_models_v2.types.dialog_state._serialize_json(
            value["failure_next_step"]
        )
    if "failure_conditional" in value:
        import capo_lex_models_v2.types.conditional_specification

        out["failureConditional"] = (
            capo_lex_models_v2.types.conditional_specification._serialize_json(
                value["failure_conditional"]
            )
        )
    if "code_hook" in value:
        import capo_lex_models_v2.types.dialog_code_hook_invocation_setting

        out["codeHook"] = (
            capo_lex_models_v2.types.dialog_code_hook_invocation_setting._serialize_json(
                value["code_hook"]
            )
        )
    if "elicitation_code_hook" in value:
        import capo_lex_models_v2.types.elicitation_code_hook_invocation_setting

        out["elicitationCodeHook"] = (
            capo_lex_models_v2.types.elicitation_code_hook_invocation_setting._serialize_json(
                value["elicitation_code_hook"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SlotCaptureSetting:
    out: SlotCaptureSetting = {}  # type: ignore[typeddict-item]
    if data.get("captureResponse") is not None:
        import capo_lex_models_v2.types.response_specification

        out["capture_response"] = (
            capo_lex_models_v2.types.response_specification._deserialize_json(
                data["captureResponse"]
            )
        )
    if data.get("captureNextStep") is not None:
        import capo_lex_models_v2.types.dialog_state

        out["capture_next_step"] = (
            capo_lex_models_v2.types.dialog_state._deserialize_json(
                data["captureNextStep"]
            )
        )
    if data.get("captureConditional") is not None:
        import capo_lex_models_v2.types.conditional_specification

        out["capture_conditional"] = (
            capo_lex_models_v2.types.conditional_specification._deserialize_json(
                data["captureConditional"]
            )
        )
    if data.get("failureResponse") is not None:
        import capo_lex_models_v2.types.response_specification

        out["failure_response"] = (
            capo_lex_models_v2.types.response_specification._deserialize_json(
                data["failureResponse"]
            )
        )
    if data.get("failureNextStep") is not None:
        import capo_lex_models_v2.types.dialog_state

        out["failure_next_step"] = (
            capo_lex_models_v2.types.dialog_state._deserialize_json(
                data["failureNextStep"]
            )
        )
    if data.get("failureConditional") is not None:
        import capo_lex_models_v2.types.conditional_specification

        out["failure_conditional"] = (
            capo_lex_models_v2.types.conditional_specification._deserialize_json(
                data["failureConditional"]
            )
        )
    if data.get("codeHook") is not None:
        import capo_lex_models_v2.types.dialog_code_hook_invocation_setting

        out["code_hook"] = (
            capo_lex_models_v2.types.dialog_code_hook_invocation_setting._deserialize_json(
                data["codeHook"]
            )
        )
    if data.get("elicitationCodeHook") is not None:
        import capo_lex_models_v2.types.elicitation_code_hook_invocation_setting

        out["elicitation_code_hook"] = (
            capo_lex_models_v2.types.elicitation_code_hook_invocation_setting._deserialize_json(
                data["elicitationCodeHook"]
            )
        )
    return out
