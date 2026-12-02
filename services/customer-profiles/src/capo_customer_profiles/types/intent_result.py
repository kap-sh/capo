"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type
    import capo_customer_profiles.types.sensitive_string1_to255
    import capo_customer_profiles.types.sensitive_string1_to4000


class IntentResult(TypedDict, closed=True):
    intent_type: "capo_customer_profiles.types.intent_type.IntentType"
    """<p>The intent type.</p>"""
    summary: NotRequired[
        "capo_customer_profiles.types.sensitive_string1_to4000.sensitiveString1To4000"
    ]
    """<p>A natural language summary of the intent. This is returned for the <code>WEB_SESSION_SUMMARY</code> and <code>LAST_SEARCH_INTENT</code> intent types.</p>"""
    value: NotRequired[
        "capo_customer_profiles.types.sensitive_string1_to255.sensitiveString1To255"
    ]
    """<p>The classification of the intent, such as <code>HIGH</code> or <code>LOW</code>. This is returned for the <code>PRICE_SENSITIVITY</code> and <code>UPGRADE_UPSELL_PROPENSITY</code> intent types.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IntentResult) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_type

    out["IntentType"] = capo_customer_profiles.types.intent_type.serialize_json(
        value["intent_type"]
    )
    if "summary" in value:
        out["Summary"] = value["summary"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def deserialize_json(data: dict) -> IntentResult:
    out: IntentResult = {}  # type: ignore[typeddict-item]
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
    if data.get("Summary") is not None:
        out["summary"] = data["Summary"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out


def redact_sensitive(value: IntentResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
