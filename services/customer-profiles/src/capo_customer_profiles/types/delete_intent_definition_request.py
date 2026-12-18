"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteIntentDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.name


class DeleteIntentDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the Customer Profiles domain.</p>"""
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent definition. The only supported value is <code>DEFAULT</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIntentDefinitionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIntentDefinitionRequest:
    out: DeleteIntentDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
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
    return out
