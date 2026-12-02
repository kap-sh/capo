"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetIntentDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_config_list
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.timestamp


class GetIntentDefinitionResponse(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the Customer Profiles domain.</p>"""
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent definition.</p>"""
    intents: "capo_customer_profiles.types.intent_config_list.IntentConfigList"
    """<p>The intent configurations of the intent definition.</p>"""
    created_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the intent definition was created.</p>"""
    last_updated_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the intent definition was most recently updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntentDefinitionResponse) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_customer_profiles.types.intent_domain

    out["IntentDomain"] = capo_customer_profiles.types.intent_domain.serialize_json(
        value["intent_domain"]
    )
    import capo_customer_profiles.types.intent_config_list

    out["Intents"] = capo_customer_profiles.types.intent_config_list.serialize_json(
        value["intents"]
    )
    import capo_customer_profiles.types.timestamp

    out["CreatedAt"] = capo_customer_profiles.types.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_customer_profiles.types.timestamp

    out["LastUpdatedAt"] = capo_customer_profiles.types.timestamp.serialize_json(
        value["last_updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetIntentDefinitionResponse:
    out: GetIntentDefinitionResponse = {}  # type: ignore[typeddict-item]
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
        import capo_customer_profiles.types.intent_config_list

        out["intents"] = (
            capo_customer_profiles.types.intent_config_list.deserialize_json(
                data["Intents"]
            )
        )
    else:
        out["intents"] = []
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp.deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
