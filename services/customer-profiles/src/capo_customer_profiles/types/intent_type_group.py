"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentTypeGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.intent_type_info_list


class IntentTypeGroup(TypedDict, closed=True):
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain.</p>"""
    types: "capo_customer_profiles.types.intent_type_info_list.IntentTypeInfoList"
    """<p>The intent types that are available for the intent domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IntentTypeGroup) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_domain

    out["IntentDomain"] = capo_customer_profiles.types.intent_domain.serialize_json(
        value["intent_domain"]
    )
    import capo_customer_profiles.types.intent_type_info_list

    out["Types"] = capo_customer_profiles.types.intent_type_info_list.serialize_json(
        value["types"]
    )
    return out


def deserialize_json(data: dict) -> IntentTypeGroup:
    out: IntentTypeGroup = {}  # type: ignore[typeddict-item]
    if data.get("IntentDomain") is not None:
        import capo_customer_profiles.types.intent_domain

        out["intent_domain"] = (
            capo_customer_profiles.types.intent_domain.deserialize_json(
                data["IntentDomain"]
            )
        )
    else:
        import typing

        out["intent_domain"] = typing.cast(
            "capo_customer_profiles.types.intent_domain.IntentDomain", ""
        )
    if data.get("Types") is not None:
        import capo_customer_profiles.types.intent_type_info_list

        out["types"] = (
            capo_customer_profiles.types.intent_type_info_list.deserialize_json(
                data["Types"]
            )
        )
    else:
        out["types"] = []
    return out
