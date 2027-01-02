"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CreatePublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.identifier
    import capo_agent_registry_control.types.tag_map


class CreatePublisherRequest(TypedDict, closed=True):
    value: "capo_agent_registry_control.types.identifier.Identifier"
    """<p>The domain that the publisher represents.</p>"""
    tags: NotRequired["capo_agent_registry_control.types.tag_map.TagMap"]
    """<p>The tags to attach to the publisher. Each tag is a key-value pair. You can attach up to 50 tags.</p>"""
    client_token: NotRequired[
        "capo_agent_registry_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the existing publisher instead of creating a new one.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePublisherRequest) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.identifier

    out["value"] = capo_agent_registry_control.types.identifier._serialize_json(
        value["value"]
    )
    if "tags" in value:
        import capo_agent_registry_control.types.tag_map

        out["tags"] = capo_agent_registry_control.types.tag_map._serialize_json(
            value["tags"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
