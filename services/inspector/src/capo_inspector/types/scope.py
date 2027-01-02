"""Generated from Smithy shape ``com.amazonaws.inspector#Scope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.scope_type
    import capo_inspector.types.scope_value


class Scope(TypedDict, closed=True):
    key: NotRequired["capo_inspector.types.scope_type.ScopeType"]
    """<p>The type of the scope.</p>"""
    value: NotRequired["capo_inspector.types.scope_value.ScopeValue"]
    """<p>The resource identifier for the specified scope type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Scope:
    out: Scope = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        import capo_inspector.types.scope_type

        out["key"] = capo_inspector.types.scope_type._deserialize_aws_json_1_1(
            data["key"]
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
