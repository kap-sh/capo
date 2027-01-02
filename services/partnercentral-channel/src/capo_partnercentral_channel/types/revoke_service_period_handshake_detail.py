"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#RevokeServicePeriodHandshakeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.minimum_notice_days
    import capo_partnercentral_channel.types.note
    import capo_partnercentral_channel.types.service_period_type


class RevokeServicePeriodHandshakeDetail(TypedDict, closed=True):
    note: NotRequired["capo_partnercentral_channel.types.note.Note"]
    """<p>A note explaining the reason for revoking the service period.</p>"""
    service_period_type: NotRequired[
        "capo_partnercentral_channel.types.service_period_type.ServicePeriodType"
    ]
    """<p>The type of service period being revoked.</p>"""
    minimum_notice_days: NotRequired[
        "capo_partnercentral_channel.types.minimum_notice_days.MinimumNoticeDays"
    ]
    """<p>The minimum number of days notice required for revocation.</p>"""
    start_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The start date of the service period being revoked.</p>"""
    end_date: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The end date of the service period being revoked.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RevokeServicePeriodHandshakeDetail:
    out: RevokeServicePeriodHandshakeDetail = {}  # type: ignore[typeddict-item]
    if data.get("note") is not None:
        out["note"] = data["note"]
    if data.get("servicePeriodType") is not None:
        import capo_partnercentral_channel.types.service_period_type

        out["service_period_type"] = (
            capo_partnercentral_channel.types.service_period_type._deserialize_aws_json_1_0(
                data["servicePeriodType"]
            )
        )
    if data.get("minimumNoticeDays") is not None:
        out["minimum_notice_days"] = data["minimumNoticeDays"]
    if data.get("startDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["start_date"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["startDate"]
            )
        )
    if data.get("endDate") is not None:
        import capo_partnercentral_channel.types.date_time

        out["end_date"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["endDate"]
            )
        )
    return out
