"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationVersionStatusHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class RegistrationVersionStatusHistory(TypedDict, closed=True):
    draft_timestamp: "datetime.datetime"
    """<p>The time when the registration was in the draft state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    submitted_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the submitted state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    aws_reviewing_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the AWS reviewing state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    reviewing_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the reviewing state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    requires_authentication_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the requires authentication state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    approved_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the approved state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    discarded_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the discarded state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    denied_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the denied state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    revoked_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the revoked state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""
    archived_timestamp: NotRequired["datetime.datetime"]
    """<p>The time when the registration was in the archived state, in <a href="https://www.epochconverter.com/">UNIX epoch time</a> format.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RegistrationVersionStatusHistory:
    out: RegistrationVersionStatusHistory = {}  # type: ignore[typeddict-item]
    if data.get("DraftTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["draft_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["DraftTimestamp"]
            )
        )
    else:
        import datetime

        out["draft_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("SubmittedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["submitted_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["SubmittedTimestamp"]
            )
        )
    if data.get("AwsReviewingTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["aws_reviewing_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["AwsReviewingTimestamp"]
            )
        )
    if data.get("ReviewingTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["reviewing_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["ReviewingTimestamp"]
            )
        )
    if data.get("RequiresAuthenticationTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["requires_authentication_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["RequiresAuthenticationTimestamp"]
            )
        )
    if data.get("ApprovedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["approved_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["ApprovedTimestamp"]
            )
        )
    if data.get("DiscardedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["discarded_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["DiscardedTimestamp"]
            )
        )
    if data.get("DeniedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["denied_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["DeniedTimestamp"]
            )
        )
    if data.get("RevokedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["revoked_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["RevokedTimestamp"]
            )
        )
    if data.get("ArchivedTimestamp") is not None:
        import capo_pinpoint_sms_voice_v2.types._prelude.timestamp

        out["archived_timestamp"] = (
            capo_pinpoint_sms_voice_v2.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["ArchivedTimestamp"]
            )
        )
    return out
