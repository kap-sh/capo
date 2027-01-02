"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DescriptorSource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.descriptor_source_from_url


class DescriptorSource(TypedDict, closed=True):
    from_url: NotRequired[
        "capo_agent_registry_control.types.descriptor_source_from_url.DescriptorSourceFromUrl"
    ]
    """<p>URL-based descriptor source, populated when descriptor content is synchronized from a URL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescriptorSource) -> dict:
    out: dict = {}
    if "from_url" in value:
        import capo_agent_registry_control.types.descriptor_source_from_url

        out["fromUrl"] = (
            capo_agent_registry_control.types.descriptor_source_from_url._serialize_json(
                value["from_url"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DescriptorSource:
    out: DescriptorSource = {}  # type: ignore[typeddict-item]
    if data.get("fromUrl") is not None:
        import capo_agent_registry_control.types.descriptor_source_from_url

        out["from_url"] = (
            capo_agent_registry_control.types.descriptor_source_from_url._deserialize_json(
                data["fromUrl"]
            )
        )
    return out


def _redact_sensitive(value: DescriptorSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "from_url" in value:
        import capo_agent_registry_control.types.descriptor_source_from_url

        out["from_url"] = (
            capo_agent_registry_control.types.descriptor_source_from_url._redact_sensitive(
                value["from_url"]
            )
        )
    return out
