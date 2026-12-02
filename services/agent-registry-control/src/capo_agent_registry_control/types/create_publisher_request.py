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
def serialize_json(value: CreatePublisherRequest) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.identifier

    out["value"] = capo_agent_registry_control.types.identifier.serialize_json(
        value["value"]
    )
    if "tags" in value:
        import capo_agent_registry_control.types.tag_map

        out["tags"] = capo_agent_registry_control.types.tag_map.serialize_json(
            value["tags"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreatePublisherRequest:
    out: CreatePublisherRequest = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        import capo_agent_registry_control.types.identifier

        out["value"] = capo_agent_registry_control.types.identifier.deserialize_json(
            data["value"]
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    if data.get("tags") is not None:
        import capo_agent_registry_control.types.tag_map

        out["tags"] = capo_agent_registry_control.types.tag_map.deserialize_json(
            data["tags"]
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
