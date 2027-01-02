"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentBindingPropertiesValueProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.predicate_list


class ComponentBindingPropertiesValueProperties(TypedDict, closed=True):
    model: NotRequired["str"]
    """<p>An Amplify DataStore model.</p>"""
    field: NotRequired["str"]
    """<p>The field to bind the data to.</p>"""
    predicates: NotRequired["capo_amplifyuibuilder.types.predicate_list.PredicateList"]
    """<p>A list of predicates for binding a component's properties to data.</p>"""
    user_attribute: NotRequired["str"]
    """<p>An authenticated user attribute.</p>"""
    bucket: NotRequired["str"]
    """<p>An Amazon S3 bucket.</p>"""
    key: NotRequired["str"]
    """<p>The storage key for an Amazon S3 bucket.</p>"""
    default_value: NotRequired["str"]
    """<p>The default value to assign to the property.</p>"""
    slot_name: NotRequired["str"]
    """<p>The name of a component slot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentBindingPropertiesValueProperties) -> dict:
    out: dict = {}
    if "model" in value:
        out["model"] = value["model"]
    if "field" in value:
        out["field"] = value["field"]
    if "predicates" in value:
        import capo_amplifyuibuilder.types.predicate_list

        out["predicates"] = capo_amplifyuibuilder.types.predicate_list._serialize_json(
            value["predicates"]
        )
    if "user_attribute" in value:
        out["userAttribute"] = value["user_attribute"]
    if "bucket" in value:
        out["bucket"] = value["bucket"]
    if "key" in value:
        out["key"] = value["key"]
    if "default_value" in value:
        out["defaultValue"] = value["default_value"]
    if "slot_name" in value:
        out["slotName"] = value["slot_name"]
    return out


def _deserialize_json(data: dict) -> ComponentBindingPropertiesValueProperties:
    out: ComponentBindingPropertiesValueProperties = {}  # type: ignore[typeddict-item]
    if data.get("model") is not None:
        out["model"] = data["model"]
    if data.get("field") is not None:
        out["field"] = data["field"]
    if data.get("predicates") is not None:
        import capo_amplifyuibuilder.types.predicate_list

        out["predicates"] = (
            capo_amplifyuibuilder.types.predicate_list._deserialize_json(
                data["predicates"]
            )
        )
    if data.get("userAttribute") is not None:
        out["user_attribute"] = data["userAttribute"]
    if data.get("bucket") is not None:
        out["bucket"] = data["bucket"]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    if data.get("slotName") is not None:
        out["slot_name"] = data["slotName"]
    return out
