"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_error_code
    import capo_customer_profiles.types.intent_error_message_string
    import capo_customer_profiles.types.intent_type


class IntentError(TypedDict, closed=True):
    intent_type: "capo_customer_profiles.types.intent_type.IntentType"
    """<p>The intent type that couldn't be generated.</p>"""
    code: "capo_customer_profiles.types.intent_error_code.IntentErrorCode"
    """<p>The error code that describes why the intent couldn't be generated.</p>"""
    message: NotRequired[
        "capo_customer_profiles.types.intent_error_message_string.IntentErrorMessageString"
    ]
    """<p>A message that describes the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntentError:
    out: IntentError = {}  # type: ignore[typeddict-item]
    if data.get("IntentType") is not None:
        import capo_customer_profiles.types.intent_type

        out["intent_type"] = capo_customer_profiles.types.intent_type._deserialize_json(
            data["IntentType"]
        )
    else:
        import typing

        out["intent_type"] = typing.cast(
            "capo_customer_profiles.types.intent_type.IntentType", ""
        )
    if data.get("Code") is not None:
        import capo_customer_profiles.types.intent_error_code

        out["code"] = capo_customer_profiles.types.intent_error_code._deserialize_json(
            data["Code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_customer_profiles.types.intent_error_code.IntentErrorCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
