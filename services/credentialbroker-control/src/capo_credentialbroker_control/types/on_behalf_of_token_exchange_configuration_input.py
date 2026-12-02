"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OnBehalfOfTokenExchangeConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.subject_token_source_configuration
    import capo_credentialbroker_control.types.token_exchange_actor_configuration_input
    import capo_credentialbroker_control.types.token_exchange_requester_configuration_input


class OnBehalfOfTokenExchangeConfigurationInput(TypedDict, closed=True):
    subject_token_source: "capo_credentialbroker_control.types.subject_token_source_configuration.SubjectTokenSourceConfiguration"
    """<p>Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member.</p>"""
    token_exchange_actor_configuration: NotRequired[
        "capo_credentialbroker_control.types.token_exchange_actor_configuration_input.TokenExchangeActorConfigurationInput"
    ]
    """<p>The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token.</p>"""
    token_exchange_requester_configuration: NotRequired[
        "capo_credentialbroker_control.types.token_exchange_requester_configuration_input.TokenExchangeRequesterConfigurationInput"
    ]
    """<p>How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: OnBehalfOfTokenExchangeConfigurationInput) -> dict:
    out: dict = {}
    import capo_credentialbroker_control.types.subject_token_source_configuration

    out["subjectTokenSource"] = (
        capo_credentialbroker_control.types.subject_token_source_configuration.serialize_json(
            value["subject_token_source"]
        )
    )
    if "token_exchange_actor_configuration" in value:
        import capo_credentialbroker_control.types.token_exchange_actor_configuration_input

        out["tokenExchangeActorConfiguration"] = (
            capo_credentialbroker_control.types.token_exchange_actor_configuration_input.serialize_json(
                value["token_exchange_actor_configuration"]
            )
        )
    if "token_exchange_requester_configuration" in value:
        import capo_credentialbroker_control.types.token_exchange_requester_configuration_input

        out["tokenExchangeRequesterConfiguration"] = (
            capo_credentialbroker_control.types.token_exchange_requester_configuration_input.serialize_json(
                value["token_exchange_requester_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> OnBehalfOfTokenExchangeConfigurationInput:
    out: OnBehalfOfTokenExchangeConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("subjectTokenSource") is not None:
        import capo_credentialbroker_control.types.subject_token_source_configuration

        out["subject_token_source"] = (
            capo_credentialbroker_control.types.subject_token_source_configuration.deserialize_json(
                data["subjectTokenSource"]
            )
        )
    else:
        out["subject_token_source"] = {"$unknown": {"name": ""}}
    if data.get("tokenExchangeActorConfiguration") is not None:
        import capo_credentialbroker_control.types.token_exchange_actor_configuration_input

        out["token_exchange_actor_configuration"] = (
            capo_credentialbroker_control.types.token_exchange_actor_configuration_input.deserialize_json(
                data["tokenExchangeActorConfiguration"]
            )
        )
    if data.get("tokenExchangeRequesterConfiguration") is not None:
        import capo_credentialbroker_control.types.token_exchange_requester_configuration_input

        out["token_exchange_requester_configuration"] = (
            capo_credentialbroker_control.types.token_exchange_requester_configuration_input.deserialize_json(
                data["tokenExchangeRequesterConfiguration"]
            )
        )
    return out


def redact_sensitive(
    value: OnBehalfOfTokenExchangeConfigurationInput,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token_exchange_requester_configuration" in value:
        import capo_credentialbroker_control.types.token_exchange_requester_configuration_input

        out["token_exchange_requester_configuration"] = (
            capo_credentialbroker_control.types.token_exchange_requester_configuration_input.redact_sensitive(
                value["token_exchange_requester_configuration"]
            )
        )
    return out
