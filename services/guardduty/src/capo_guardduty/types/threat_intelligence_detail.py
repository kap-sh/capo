"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatIntelligenceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.threat_names


class ThreatIntelligenceDetail(TypedDict, closed=True):
    threat_list_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the threat intelligence list that triggered the finding.</p>"""
    threat_names: NotRequired["capo_guardduty.types.threat_names.ThreatNames"]
    """<p>A list of names of the threats in the threat intelligence list that triggered the finding.</p>"""
    threat_file_sha256: NotRequired["capo_guardduty.types.string.String"]
    """<p>SHA256 of the file that generated the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThreatIntelligenceDetail:
    out: ThreatIntelligenceDetail = {}  # type: ignore[typeddict-item]
    if data.get("threatListName") is not None:
        out["threat_list_name"] = data["threatListName"]
    if data.get("threatNames") is not None:
        import capo_guardduty.types.threat_names

        out["threat_names"] = capo_guardduty.types.threat_names._deserialize_json(
            data["threatNames"]
        )
    if data.get("threatFileSha256") is not None:
        out["threat_file_sha256"] = data["threatFileSha256"]
    return out
