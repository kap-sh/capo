"""Generated from Smithy shape ``com.amazonaws.connect#PrimaryAttributeAccessControlConfigurationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.primary_attribute_values_set


class PrimaryAttributeAccessControlConfigurationItem(TypedDict, closed=True):
    primary_attribute_values: NotRequired[
        "capo_connect.types.primary_attribute_values_set.PrimaryAttributeValuesSet"
    ]
    """<p>The item's primary attribute values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrimaryAttributeAccessControlConfigurationItem) -> dict:
    out: dict = {}
    if "primary_attribute_values" in value:
        import capo_connect.types.primary_attribute_values_set

        out["PrimaryAttributeValues"] = (
            capo_connect.types.primary_attribute_values_set._serialize_json(
                value["primary_attribute_values"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PrimaryAttributeAccessControlConfigurationItem:
    out: PrimaryAttributeAccessControlConfigurationItem = {}  # type: ignore[typeddict-item]
    if data.get("PrimaryAttributeValues") is not None:
        import capo_connect.types.primary_attribute_values_set

        out["primary_attribute_values"] = (
            capo_connect.types.primary_attribute_values_set._deserialize_json(
                data["PrimaryAttributeValues"]
            )
        )
    return out
