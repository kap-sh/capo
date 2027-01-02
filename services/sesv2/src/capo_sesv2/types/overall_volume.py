"""Generated from Smithy shape ``com.amazonaws.sesv2#OverallVolume``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.domain_isp_placements
    import capo_sesv2.types.percentage
    import capo_sesv2.types.volume_statistics


class OverallVolume(TypedDict, closed=True):
    volume_statistics: NotRequired[
        "capo_sesv2.types.volume_statistics.VolumeStatistics"
    ]
    """<p>An object that contains information about the numbers of messages that arrived in recipients' inboxes and junk mail folders.</p>"""
    read_rate_percent: NotRequired["capo_sesv2.types.percentage.Percentage"]
    """<p>The percentage of emails that were sent from the domain that were read by their recipients.</p>"""
    domain_isp_placements: NotRequired[
        "capo_sesv2.types.domain_isp_placements.DomainIspPlacements"
    ]
    """<p>An object that contains inbox and junk mail placement metrics for individual email providers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OverallVolume:
    out: OverallVolume = {}  # type: ignore[typeddict-item]
    if data.get("VolumeStatistics") is not None:
        import capo_sesv2.types.volume_statistics

        out["volume_statistics"] = capo_sesv2.types.volume_statistics._deserialize_json(
            data["VolumeStatistics"]
        )
    if data.get("ReadRatePercent") is not None:
        out["read_rate_percent"] = float(data["ReadRatePercent"])
    if data.get("DomainIspPlacements") is not None:
        import capo_sesv2.types.domain_isp_placements

        out["domain_isp_placements"] = (
            capo_sesv2.types.domain_isp_placements._deserialize_json(
                data["DomainIspPlacements"]
            )
        )
    return out
