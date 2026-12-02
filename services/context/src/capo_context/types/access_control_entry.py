"""Generated from Smithy shape ``com.amazonaws.context#AccessControlEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_effect
    import capo_context.types.principal_id
    import capo_context.types.principal_type


class AccessControlEntry(TypedDict, closed=True):
    access: "capo_context.types.access_effect.AccessEffect"
    """<p>Specifies whether the principal can see the information.</p> <p>Valid values:</p> <ul> <li> <p> <code>ALLOW</code> - Access is allowed.</p> </li> <li> <p> <code>DENY</code> - Access is denied.</p> </li> </ul>"""
    principal_id: "capo_context.types.principal_id.PrincipalId"
    """<p>The principal's opaque user or group ID, or <code>*</code> for every reader authorized on the resource.</p>"""
    principal_type: NotRequired["capo_context.types.principal_type.PrincipalType"]
    """<p>Specifies whether <code>principalId</code> names a user or a group. Required unless <code>principalId</code> is <code>*</code>, where it is ignored.</p> <p>Valid values:</p> <ul> <li> <p> <code>USER</code> - An end user.</p> </li> <li> <p> <code>GROUP</code> - A group of end users.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AccessControlEntry) -> dict:
    out: dict = {}
    import capo_context.types.access_effect

    out["access"] = capo_context.types.access_effect.serialize_cbor(value["access"])
    out["principalId"] = value["principal_id"]
    if "principal_type" in value:
        import capo_context.types.principal_type

        out["principalType"] = capo_context.types.principal_type.serialize_cbor(
            value["principal_type"]
        )
    return out


def deserialize_cbor(data: dict) -> AccessControlEntry:
    out: AccessControlEntry = {}  # type: ignore[typeddict-item]
    if data.get("access") is not None:
        import capo_context.types.access_effect

        out["access"] = capo_context.types.access_effect.deserialize_cbor(
            data["access"]
        )
    else:
        import typing

        out["access"] = typing.cast("capo_context.types.access_effect.AccessEffect", "")
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    else:
        out["principal_id"] = ""
    if data.get("principalType") is not None:
        import capo_context.types.principal_type

        out["principal_type"] = capo_context.types.principal_type.deserialize_cbor(
            data["principalType"]
        )
    return out


def redact_sensitive(value: AccessControlEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "principal_id" in value:
        out["principal_id"] = "*** Sensitive Data Redacted ***"
    return out
