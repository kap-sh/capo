"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type
    import capo_customer_profiles.types.text


class IntentTypeInfo(TypedDict, closed=True):
    intent_type: "capo_customer_profiles.types.intent_type.IntentType"
    """<p>The intent type.</p>"""
    description: "capo_customer_profiles.types.text.text"
    """<p>A description of the intent type.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IntentTypeInfo) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_type

    out["IntentType"] = capo_customer_profiles.types.intent_type.serialize_json(
        value["intent_type"]
    )
    out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> IntentTypeInfo:
    out: IntentTypeInfo = {}  # type: ignore[typeddict-item]
    if data.get("IntentType") is not None:
        import capo_customer_profiles.types.intent_type

        out["intent_type"] = capo_customer_profiles.types.intent_type.deserialize_json(
            data["IntentType"]
        )
    else:
        import typing

        out["intent_type"] = typing.cast(
            "capo_customer_profiles.types.intent_type.IntentType", ""
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    else:
        out["description"] = ""
    return out
