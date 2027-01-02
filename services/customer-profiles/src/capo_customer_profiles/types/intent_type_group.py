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
def _deserialize_json(data: dict) -> IntentTypeGroup:
    out: IntentTypeGroup = {}  # type: ignore[typeddict-item]
    if data.get("IntentDomain") is not None:
        import capo_customer_profiles.types.intent_domain

        out["intent_domain"] = (
            capo_customer_profiles.types.intent_domain._deserialize_json(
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
            capo_customer_profiles.types.intent_type_info_list._deserialize_json(
                data["Types"]
            )
        )
    else:
        out["types"] = []
    return out
