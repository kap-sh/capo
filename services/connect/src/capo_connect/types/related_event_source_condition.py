"""Generated from Smithy shape ``com.amazonaws.connect#RelatedEventSourceCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.event_attribute_name
    import capo_connect.types.related_event_source_attribute_condition


class RelatedEventSourceCondition(TypedDict, closed=True):
    attribute: "capo_connect.types.event_attribute_name.EventAttributeName"
    """<p>An attribute of the related event source, specified without an <code>Alias</code> prefix.</p>"""
    condition: "capo_connect.types.related_event_source_attribute_condition.RelatedEventSourceAttributeCondition"
    """<p>The condition that the attribute's value must meet.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedEventSourceCondition) -> dict:
    out: dict = {}
    out["Attribute"] = value["attribute"]
    import capo_connect.types.related_event_source_attribute_condition

    out["Condition"] = (
        capo_connect.types.related_event_source_attribute_condition._serialize_json(
            value["condition"]
        )
    )
    return out


def _deserialize_json(data: dict) -> RelatedEventSourceCondition:
    out: RelatedEventSourceCondition = {}  # type: ignore[typeddict-item]
    if data.get("Attribute") is not None:
        out["attribute"] = data["Attribute"]
    else:
        out["attribute"] = ""
    if data.get("Condition") is not None:
        import capo_connect.types.related_event_source_attribute_condition

        out["condition"] = (
            capo_connect.types.related_event_source_attribute_condition._deserialize_json(
                data["Condition"]
            )
        )
    else:
        out["condition"] = {"$unknown": {"name": ""}}
    return out
