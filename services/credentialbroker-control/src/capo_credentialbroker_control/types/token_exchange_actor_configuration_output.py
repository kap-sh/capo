"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TokenExchangeActorConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.actor_token_content
    import capo_credentialbroker_control.types.scope_list


class TokenExchangeActorConfigurationOutput(TypedDict, closed=True):
    actor_token_content: (
        "capo_credentialbroker_control.types.actor_token_content.ActorTokenContent"
    )
    """<p>What the actor token in an on-behalf-of exchange asserts. The actor token identifies the party performing the exchange, as distinct from the user it acts for.</p>"""
    actor_token_scopes: NotRequired[
        "capo_credentialbroker_control.types.scope_list.ScopeList"
    ]
    """<p>OAuth scopes to request. The authorization server decides which of them it grants, so the issued token may carry fewer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TokenExchangeActorConfigurationOutput:
    out: TokenExchangeActorConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("actorTokenContent") is not None:
        import capo_credentialbroker_control.types.actor_token_content

        out["actor_token_content"] = (
            capo_credentialbroker_control.types.actor_token_content._deserialize_json(
                data["actorTokenContent"]
            )
        )
    else:
        import typing

        out["actor_token_content"] = typing.cast(
            "capo_credentialbroker_control.types.actor_token_content.ActorTokenContent",
            "",
        )
    if data.get("actorTokenScopes") is not None:
        import capo_credentialbroker_control.types.scope_list

        out["actor_token_scopes"] = (
            capo_credentialbroker_control.types.scope_list._deserialize_json(
                data["actorTokenScopes"]
            )
        )
    return out
