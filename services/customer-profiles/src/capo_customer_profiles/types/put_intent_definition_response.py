"""Generated from Smithy shape ``com.amazonaws.customerprofiles#PutIntentDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.arn
    import capo_customer_profiles.types.intent_config_list
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.tag_map
    import capo_customer_profiles.types.timestamp


class PutIntentDefinitionResponse(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the Customer Profiles domain.</p>"""
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent definition.</p>"""
    intent_definition_arn: "capo_customer_profiles.types.arn.Arn"
    """<p>The Amazon Resource Name of the intent definition.</p>"""
    intents: "capo_customer_profiles.types.intent_config_list.IntentConfigList"
    """<p>The intent configurations of the intent definition.</p>"""
    created_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the intent definition was created.</p>"""
    last_updated_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the intent definition was most recently updated.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutIntentDefinitionResponse:
    out: PutIntentDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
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
    if data.get("IntentDefinitionArn") is not None:
        out["intent_definition_arn"] = data["IntentDefinitionArn"]
    else:
        out["intent_definition_arn"] = ""
    if data.get("Intents") is not None:
        import capo_customer_profiles.types.intent_config_list

        out["intents"] = (
            capo_customer_profiles.types.intent_config_list._deserialize_json(
                data["Intents"]
            )
        )
    else:
        out["intents"] = []
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("Tags") is not None:
        import capo_customer_profiles.types.tag_map

        out["tags"] = capo_customer_profiles.types.tag_map._deserialize_json(
            data["Tags"]
        )
    return out
