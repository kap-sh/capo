"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CreateStageResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.participant_token_list
    import capo_ivs_realtime.types.stage


class CreateStageResponse(TypedDict, closed=True):
    stage: NotRequired["capo_ivs_realtime.types.stage.Stage"]
    """<p>The stage that was created.</p>"""
    participant_tokens: NotRequired[
        "capo_ivs_realtime.types.participant_token_list.ParticipantTokenList"
    ]
    """<p>Participant tokens attached to the stage. These correspond to the <code>participants</code> in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateStageResponse:
    out: CreateStageResponse = {}  # type: ignore[typeddict-item]
    if data.get("stage") is not None:
        import capo_ivs_realtime.types.stage

        out["stage"] = capo_ivs_realtime.types.stage._deserialize_json(data["stage"])
    if data.get("participantTokens") is not None:
        import capo_ivs_realtime.types.participant_token_list

        out["participant_tokens"] = (
            capo_ivs_realtime.types.participant_token_list._deserialize_json(
                data["participantTokens"]
            )
        )
    return out


def _redact_sensitive(value: CreateStageResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "participant_tokens" in value:
        import capo_ivs_realtime.types.participant_token_list

        out["participant_tokens"] = (
            capo_ivs_realtime.types.participant_token_list._redact_sensitive(
                value["participant_tokens"]
            )
        )
    return out
