"""Generated from Smithy shape ``com.amazonaws.securityagent#CreatePrivateConnectionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.private_connection_mode
    import capo_securityagent.types.private_connection_name
    import capo_securityagent.types.tag_map


class CreatePrivateConnectionInput(TypedDict, closed=True):
    private_connection_name: (
        "capo_securityagent.types.private_connection_name.PrivateConnectionName"
    )
    """<p>A unique name for the private connection within your account.</p>"""
    mode: "capo_securityagent.types.private_connection_mode.PrivateConnectionMode"
    """<p>The configuration for the private connection. Specify either a service-managed or a self-managed mode.</p>"""
    tags: NotRequired["capo_securityagent.types.tag_map.TagMap"]
    """<p>The tags to attach to the private connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePrivateConnectionInput) -> dict:
    out: dict = {}
    out["privateConnectionName"] = value["private_connection_name"]
    import capo_securityagent.types.private_connection_mode

    out["mode"] = capo_securityagent.types.private_connection_mode._serialize_json(
        value["mode"]
    )
    if "tags" in value:
        import capo_securityagent.types.tag_map

        out["tags"] = capo_securityagent.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreatePrivateConnectionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "mode" in value:
        import capo_securityagent.types.private_connection_mode

        out["mode"] = (
            capo_securityagent.types.private_connection_mode._redact_sensitive(
                value["mode"]
            )
        )
    return out
