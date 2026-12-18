"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchGetIntentForProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.batch_get_intent_for_profile_request_key_name_string
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.intent_type_list
    import capo_customer_profiles.types.key_values
    import capo_customer_profiles.types.name


class BatchGetIntentForProfileRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the Customer Profiles domain.</p>"""
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent definition. The only supported value is <code>DEFAULT</code>.</p>"""
    intents: "capo_customer_profiles.types.intent_type_list.IntentTypeList"
    """<p>A list of intent types to generate. Intent types that aren't enabled in the intent definition are returned in <code>Errors</code> with the <code>INTENT_NOT_ENABLED</code> error code.</p>"""
    key_name: "capo_customer_profiles.types.batch_get_intent_for_profile_request_key_name_string.BatchGetIntentForProfileRequestKeyNameString"
    """<p>A searchable identifier of a customer profile. You can use a predefined key, such as <code>_profileId</code>, <code>_phone</code>, or <code>_email</code>, or a custom-defined key. For more information, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/mapping-key-definitions.html#object-type-mapping-default-search-keys">Key definitions in Customer Profiles object type mappings</a>.</p>"""
    key_values: "capo_customer_profiles.types.key_values.KeyValues"
    """<p>A list of key values. Provide one value for each field of the search key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetIntentForProfileRequest) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_type_list

    out["Intents"] = capo_customer_profiles.types.intent_type_list.serialize_json(
        value["intents"]
    )
    out["KeyName"] = value["key_name"]
    import capo_customer_profiles.types.key_values

    out["KeyValues"] = capo_customer_profiles.types.key_values.serialize_json(
        value["key_values"]
    )
    return out


def deserialize_json(data: dict) -> BatchGetIntentForProfileRequest:
    out: BatchGetIntentForProfileRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("Intents") is not None:
        import capo_customer_profiles.types.intent_type_list

        out["intents"] = capo_customer_profiles.types.intent_type_list.deserialize_json(
            data["Intents"]
        )
    else:
        out["intents"] = []
    if data.get("KeyName") is not None:
        out["key_name"] = data["KeyName"]
    else:
        out["key_name"] = ""
    if data.get("KeyValues") is not None:
        import capo_customer_profiles.types.key_values

        out["key_values"] = capo_customer_profiles.types.key_values.deserialize_json(
            data["KeyValues"]
        )
    else:
        out["key_values"] = []
    return out


def redact_sensitive(value: BatchGetIntentForProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "key_values" in value:
        out["key_values"] = "*** Sensitive Data Redacted ***"
    return out
