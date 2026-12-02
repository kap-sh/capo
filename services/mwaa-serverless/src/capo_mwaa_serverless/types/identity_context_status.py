"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#IdentityContextStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.identity_context_status_value
    import capo_mwaa_serverless.types.timestamp_value


class IdentityContextStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_mwaa_serverless.types.identity_context_status_value.IdentityContextStatusValue"
    ]
    """<p>The identity context has one of the following statuses:</p> <ul> <li> <p> <code>ACTIVE</code> – Scheduled runs can carry the identity context.</p> </li> <li> <p> <code>EXPIRED</code> – Scheduled runs can't carry the identity context, and they fail until you update the workflow with <code>OnBehalfOf</code> set to <code>ORIGIN_IDENTITY</code> again. Sign the update request with credentials that include the identity context that you want scheduled runs to carry.</p> </li> </ul>"""
    reason: NotRequired["str"]
    """<p>This message explains why <code>Status</code> is <code>EXPIRED</code>, for example because the identity context reached its maximum lifetime or was revoked. Amazon Managed Workflows for Apache Airflow Serverless returns this field only when <code>Status</code> is <code>EXPIRED</code>.</p>"""
    expires_at: NotRequired["capo_mwaa_serverless.types.timestamp_value.TimestampValue"]
    """<p>This value is the latest time that scheduled runs can carry the identity context, in ISO 8601 date-time format. Amazon Managed Workflows for Apache Airflow Serverless can't renew the identity context past this time. For IAM Identity Center users, the background session duration that you configure sets this limit. To extend it, update the workflow with <code>OnBehalfOf</code> set to <code>ORIGIN_IDENTITY</code> again.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: IdentityContextStatus) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_mwaa_serverless.types.identity_context_status_value

        out["Status"] = (
            capo_mwaa_serverless.types.identity_context_status_value.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "reason" in value:
        out["Reason"] = value["reason"]
    if "expires_at" in value:
        import capo_mwaa_serverless.types.timestamp_value

        out["ExpiresAt"] = (
            capo_mwaa_serverless.types.timestamp_value.serialize_aws_json_1_0(
                value["expires_at"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> IdentityContextStatus:
    out: IdentityContextStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_mwaa_serverless.types.identity_context_status_value

        out["status"] = (
            capo_mwaa_serverless.types.identity_context_status_value.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    if data.get("ExpiresAt") is not None:
        import capo_mwaa_serverless.types.timestamp_value

        out["expires_at"] = (
            capo_mwaa_serverless.types.timestamp_value.deserialize_aws_json_1_0(
                data["ExpiresAt"]
            )
        )
    return out
