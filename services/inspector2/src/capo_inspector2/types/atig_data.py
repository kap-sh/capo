"""Generated from Smithy shape ``com.amazonaws.inspector2#AtigData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.first_seen
    import capo_inspector2.types.last_seen
    import capo_inspector2.types.targets
    import capo_inspector2.types.ttps


class AtigData(TypedDict, closed=True):
    first_seen: NotRequired["capo_inspector2.types.first_seen.FirstSeen"]
    """<p>The date and time this vulnerability was first observed.</p>"""
    last_seen: NotRequired["capo_inspector2.types.last_seen.LastSeen"]
    """<p>The date and time this vulnerability was last observed.</p>"""
    targets: NotRequired["capo_inspector2.types.targets.Targets"]
    """<p>The commercial sectors this vulnerability targets.</p>"""
    ttps: NotRequired["capo_inspector2.types.ttps.Ttps"]
    """<p>The <a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a> tactics, techniques, and procedures (TTPs) associated with vulnerability.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AtigData:
    out: AtigData = {}  # type: ignore[typeddict-item]
    if data.get("firstSeen") is not None:
        import capo_inspector2.types.first_seen

        out["first_seen"] = capo_inspector2.types.first_seen._deserialize_json(
            data["firstSeen"]
        )
    if data.get("lastSeen") is not None:
        import capo_inspector2.types.last_seen

        out["last_seen"] = capo_inspector2.types.last_seen._deserialize_json(
            data["lastSeen"]
        )
    if data.get("targets") is not None:
        import capo_inspector2.types.targets

        out["targets"] = capo_inspector2.types.targets._deserialize_json(
            data["targets"]
        )
    if data.get("ttps") is not None:
        import capo_inspector2.types.ttps

        out["ttps"] = capo_inspector2.types.ttps._deserialize_json(data["ttps"])
    return out
