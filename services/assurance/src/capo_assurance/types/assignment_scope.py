"""Generated from Smithy shape ``com.amazonaws.assurance#AssignmentScope``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.scope_id
    import capo_assurance.types.scope_type


class AssignmentScope(TypedDict, closed=True):
    type: "capo_assurance.types.scope_type.ScopeType"
    """<p>The type of the scope entry. Only PROJECT is accepted; to assign across the whole environment, omit scopes rather than sending ENVIRONMENT.</p>"""
    id: "capo_assurance.types.scope_id.ScopeId"
    """<p>The identifier of the scoped resource.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssignmentScope) -> dict:
    out: dict = {}
    import capo_assurance.types.scope_type

    out["type"] = capo_assurance.types.scope_type.serialize_cbor(value["type"])
    out["id"] = value["id"]
    return out


def deserialize_cbor(data: dict) -> AssignmentScope:
    out: AssignmentScope = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.scope_type

        out["type"] = capo_assurance.types.scope_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_assurance.types.scope_type.ScopeType", "")
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
