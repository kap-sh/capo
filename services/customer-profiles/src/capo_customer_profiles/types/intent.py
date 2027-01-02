"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Intent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.intent_type


class Intent(TypedDict, closed=True):
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent. The only supported value is <code>DEFAULT</code>.</p>"""
    type: "capo_customer_profiles.types.intent_type.IntentType"
    """<p>The intent type. You can use <code>PRICE_SENSITIVITY</code>, <code>UPGRADE_UPSELL_PROPENSITY</code>, or <code>LAST_SEARCH_INTENT</code>. <code>WEB_SESSION_SUMMARY</code> can't be used in an intent filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Intent) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_domain

    out["IntentDomain"] = capo_customer_profiles.types.intent_domain._serialize_json(
        value["intent_domain"]
    )
    import capo_customer_profiles.types.intent_type

    out["Type"] = capo_customer_profiles.types.intent_type._serialize_json(
        value["type"]
    )
    return out


def _deserialize_json(data: dict) -> Intent:
    out: Intent = {}  # type: ignore[typeddict-item]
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
    if data.get("Type") is not None:
        import capo_customer_profiles.types.intent_type

        out["type"] = capo_customer_profiles.types.intent_type._deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_customer_profiles.types.intent_type.IntentType", ""
        )
    return out
