"""Generated from Smithy shape ``com.amazonaws.networkmonitor#CreateProbeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmonitor.types.probe_input
    import capo_networkmonitor.types.resource_name
    import capo_networkmonitor.types.tag_map


class CreateProbeInput(TypedDict, closed=True):
    monitor_name: "capo_networkmonitor.types.resource_name.ResourceName"
    """<p>The name of the monitor to associated with the probe. </p>"""
    probe: "capo_networkmonitor.types.probe_input.ProbeInput"
    """<p>Describes the details of an individual probe for a monitor.</p>"""
    client_token: NotRequired["str"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""
    tags: NotRequired["capo_networkmonitor.types.tag_map.TagMap"]
    """<p>The list of key-value pairs created and assigned to the probe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProbeInput) -> dict:
    out: dict = {}
    import capo_networkmonitor.types.probe_input

    out["probe"] = capo_networkmonitor.types.probe_input._serialize_json(value["probe"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_networkmonitor.types.tag_map

        out["tags"] = capo_networkmonitor.types.tag_map._serialize_json(value["tags"])
    return out
