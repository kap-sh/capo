"""Generated from Smithy shape ``com.amazonaws.context#FilterAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.filter_value


class FilterAttribute(TypedDict, closed=True):
    key: "str"
    """<p>The name of the attribute to compare. 1 to 128 characters, with no whitespace or backtick characters.</p>"""
    value: "capo_context.types.filter_value.FilterValue"
    """<p>The value to compare the attribute with. Use <code>stringListValue</code> for an <code>in</code> condition, and <code>stringValue</code>, <code>numberValue</code>, or <code>booleanValue</code> for any other condition.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FilterAttribute) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    import capo_context.types.filter_value

    out["value"] = capo_context.types.filter_value.serialize_cbor(value["value"])
    return out


def deserialize_cbor(data: dict) -> FilterAttribute:
    out: FilterAttribute = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("value") is not None:
        import capo_context.types.filter_value

        out["value"] = capo_context.types.filter_value.deserialize_cbor(data["value"])
    else:
        out["value"] = {"$unknown": {"name": ""}}
    return out
