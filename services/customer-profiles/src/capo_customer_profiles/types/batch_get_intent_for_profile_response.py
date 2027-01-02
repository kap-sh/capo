"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchGetIntentForProfileResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_error_list
    import capo_customer_profiles.types.intent_result_list


class BatchGetIntentForProfileResponse(TypedDict, closed=True):
    intents: "capo_customer_profiles.types.intent_result_list.IntentResultList"
    """<p>A list of the intents that were generated. The list is empty if no intent could be generated.</p>"""
    errors: "capo_customer_profiles.types.intent_error_list.IntentErrorList"
    """<p>A list of errors for the requested intent types that couldn't be generated. The list is empty if every requested intent was generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetIntentForProfileResponse:
    out: BatchGetIntentForProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Intents") is not None:
        import capo_customer_profiles.types.intent_result_list

        out["intents"] = (
            capo_customer_profiles.types.intent_result_list._deserialize_json(
                data["Intents"]
            )
        )
    else:
        out["intents"] = []
    if data.get("Errors") is not None:
        import capo_customer_profiles.types.intent_error_list

        out["errors"] = (
            capo_customer_profiles.types.intent_error_list._deserialize_json(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


def _redact_sensitive(value: BatchGetIntentForProfileResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "intents" in value:
        import capo_customer_profiles.types.intent_result_list

        out["intents"] = (
            capo_customer_profiles.types.intent_result_list._redact_sensitive(
                value["intents"]
            )
        )
    return out
