"""Generated from Smithy shape ``com.amazonaws.detective#IndicatorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.flagged_ip_address_detail
    import capo_detective.types.impossible_travel_detail
    import capo_detective.types.new_aso_detail
    import capo_detective.types.new_geolocation_detail
    import capo_detective.types.new_user_agent_detail
    import capo_detective.types.related_finding_detail
    import capo_detective.types.related_finding_group_detail
    import capo_detective.types.tt_ps_observed_detail


class IndicatorDetail(TypedDict, closed=True):
    tt_ps_observed_detail: NotRequired[
        "capo_detective.types.tt_ps_observed_detail.TTPsObservedDetail"
    ]
    """<p>Details about the indicator of compromise.</p>"""
    impossible_travel_detail: NotRequired[
        "capo_detective.types.impossible_travel_detail.ImpossibleTravelDetail"
    ]
    """<p>Identifies unusual and impossible user activity for an account. </p>"""
    flagged_ip_address_detail: NotRequired[
        "capo_detective.types.flagged_ip_address_detail.FlaggedIpAddressDetail"
    ]
    """<p>Suspicious IP addresses that are flagged, which indicates critical or severe threats based on threat intelligence by Detective. This indicator is derived from Amazon Web Services threat intelligence.</p>"""
    new_geolocation_detail: NotRequired[
        "capo_detective.types.new_geolocation_detail.NewGeolocationDetail"
    ]
    """<p>Contains details about the new geographic location.</p>"""
    new_aso_detail: NotRequired["capo_detective.types.new_aso_detail.NewAsoDetail"]
    """<p>Contains details about the new Autonomous System Organization (ASO).</p>"""
    new_user_agent_detail: NotRequired[
        "capo_detective.types.new_user_agent_detail.NewUserAgentDetail"
    ]
    """<p>Contains details about the new user agent.</p>"""
    related_finding_detail: NotRequired[
        "capo_detective.types.related_finding_detail.RelatedFindingDetail"
    ]
    """<p>Contains details about related findings.</p>"""
    related_finding_group_detail: NotRequired[
        "capo_detective.types.related_finding_group_detail.RelatedFindingGroupDetail"
    ]
    """<p>Contains details about related finding groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndicatorDetail:
    out: IndicatorDetail = {}  # type: ignore[typeddict-item]
    if data.get("TTPsObservedDetail") is not None:
        import capo_detective.types.tt_ps_observed_detail

        out["tt_ps_observed_detail"] = (
            capo_detective.types.tt_ps_observed_detail._deserialize_json(
                data["TTPsObservedDetail"]
            )
        )
    if data.get("ImpossibleTravelDetail") is not None:
        import capo_detective.types.impossible_travel_detail

        out["impossible_travel_detail"] = (
            capo_detective.types.impossible_travel_detail._deserialize_json(
                data["ImpossibleTravelDetail"]
            )
        )
    if data.get("FlaggedIpAddressDetail") is not None:
        import capo_detective.types.flagged_ip_address_detail

        out["flagged_ip_address_detail"] = (
            capo_detective.types.flagged_ip_address_detail._deserialize_json(
                data["FlaggedIpAddressDetail"]
            )
        )
    if data.get("NewGeolocationDetail") is not None:
        import capo_detective.types.new_geolocation_detail

        out["new_geolocation_detail"] = (
            capo_detective.types.new_geolocation_detail._deserialize_json(
                data["NewGeolocationDetail"]
            )
        )
    if data.get("NewAsoDetail") is not None:
        import capo_detective.types.new_aso_detail

        out["new_aso_detail"] = capo_detective.types.new_aso_detail._deserialize_json(
            data["NewAsoDetail"]
        )
    if data.get("NewUserAgentDetail") is not None:
        import capo_detective.types.new_user_agent_detail

        out["new_user_agent_detail"] = (
            capo_detective.types.new_user_agent_detail._deserialize_json(
                data["NewUserAgentDetail"]
            )
        )
    if data.get("RelatedFindingDetail") is not None:
        import capo_detective.types.related_finding_detail

        out["related_finding_detail"] = (
            capo_detective.types.related_finding_detail._deserialize_json(
                data["RelatedFindingDetail"]
            )
        )
    if data.get("RelatedFindingGroupDetail") is not None:
        import capo_detective.types.related_finding_group_detail

        out["related_finding_group_detail"] = (
            capo_detective.types.related_finding_group_detail._deserialize_json(
                data["RelatedFindingGroupDetail"]
            )
        )
    return out
