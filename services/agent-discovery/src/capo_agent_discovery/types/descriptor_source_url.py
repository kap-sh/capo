"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#DescriptorSourceUrl``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.url


class DescriptorSourceUrl(TypedDict, closed=True):
    url: "capo_agent_discovery.types.url.url"
    """The URL of the externally hosted descriptor content."""


# --- restJson1 ser/de ---
def serialize_json(value: DescriptorSourceUrl) -> dict:
    out: dict = {}
    out["url"] = value["url"]
    return out


def deserialize_json(data: dict) -> DescriptorSourceUrl:
    out: DescriptorSourceUrl = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    return out
