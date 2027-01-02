"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#ListConfigurationSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.configuration_sets
    import capo_pinpoint_sms_voice.types.next_token_string


class ListConfigurationSetsResponse(TypedDict, closed=True):
    configuration_sets: NotRequired[
        "capo_pinpoint_sms_voice.types.configuration_sets.ConfigurationSets"
    ]
    """An object that contains a list of configuration sets for your account in the current region."""
    next_token: NotRequired[
        "capo_pinpoint_sms_voice.types.next_token_string.NextTokenString"
    ]
    """A token returned from a previous call to ListConfigurationSets to indicate the position in the list of configuration sets."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationSetsResponse:
    out: ListConfigurationSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSets") is not None:
        import capo_pinpoint_sms_voice.types.configuration_sets

        out["configuration_sets"] = (
            capo_pinpoint_sms_voice.types.configuration_sets._deserialize_json(
                data["ConfigurationSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
