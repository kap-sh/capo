"""Generated from Smithy shape ``com.amazonaws.lakeformation#ContextAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.context_attribute_key
    import capo_lakeformation.types.context_attribute_provider_type
    import capo_lakeformation.types.context_attribute_value


class ContextAttribute(TypedDict, closed=True):
    key: NotRequired[
        "capo_lakeformation.types.context_attribute_key.ContextAttributeKey"
    ]
    """<p>The key of the attribute.</p>"""
    value: NotRequired[
        "capo_lakeformation.types.context_attribute_value.ContextAttributeValue"
    ]
    """<p>The value of the attribute.</p>"""
    provider_type: NotRequired[
        "capo_lakeformation.types.context_attribute_provider_type.ContextAttributeProviderType"
    ]
    """<p>The source of the attribute: <code>IAM</code> for IAM principal tags or <code>IDP</code> for identity provider claims.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContextAttribute) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    if "provider_type" in value:
        import capo_lakeformation.types.context_attribute_provider_type

        out["ProviderType"] = (
            capo_lakeformation.types.context_attribute_provider_type.serialize_json(
                value["provider_type"]
            )
        )
    return out


def deserialize_json(data: dict) -> ContextAttribute:
    out: ContextAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("ProviderType") is not None:
        import capo_lakeformation.types.context_attribute_provider_type

        out["provider_type"] = (
            capo_lakeformation.types.context_attribute_provider_type.deserialize_json(
                data["ProviderType"]
            )
        )
    return out
