"""Generated from Smithy shape ``com.amazonaws.coda#LinkedAccountSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.display_name
    import capo_coda.types.linked_account_arn
    import capo_coda.types.timestamp


class LinkedAccountSummary(TypedDict, closed=True):
    linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn"
    """<p>The ARN of the linked account.</p>"""
    display_name: NotRequired["capo_coda.types.display_name.DisplayName"]
    """<p>The display name that the service provider set for the linked account.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the linked account was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the linked account was last updated.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: LinkedAccountSummary) -> dict:
    out: dict = {}
    out["LinkedAccountArn"] = value["linked_account_arn"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> LinkedAccountSummary:
    out: LinkedAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("LinkedAccountArn") is not None:
        out["linked_account_arn"] = data["LinkedAccountArn"]
    else:
        out["linked_account_arn"] = ""
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
