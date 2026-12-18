"""Generated from Smithy shape ``com.amazonaws.customerprofiles#PutIntentDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_config_list
    import capo_customer_profiles.types.intent_domain
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.tag_map


class PutIntentDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the Customer Profiles domain.</p>"""
    intent_domain: "capo_customer_profiles.types.intent_domain.IntentDomain"
    """<p>The intent domain of the intent definition. The only supported value is <code>DEFAULT</code>.</p>"""
    intents: "capo_customer_profiles.types.intent_config_list.IntentConfigList"
    """<p>A list of intent configurations. Each entry configures one intent type, and each intent type can appear at most once. At least one intent type must be enabled.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. You can specify tags only when you create the intent definition. If you specify tags when you update an existing intent definition, the operation returns a <code>BadRequestException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutIntentDefinitionRequest) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_config_list

    out["Intents"] = capo_customer_profiles.types.intent_config_list.serialize_json(
        value["intents"]
    )
    if "tags" in value:
        import capo_customer_profiles.types.tag_map

        out["Tags"] = capo_customer_profiles.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> PutIntentDefinitionRequest:
    out: PutIntentDefinitionRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("Tags") is not None:
        import capo_customer_profiles.types.tag_map

        out["tags"] = capo_customer_profiles.types.tag_map.deserialize_json(
            data["Tags"]
        )
    return out
