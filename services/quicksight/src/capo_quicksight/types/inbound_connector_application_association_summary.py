"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorApplicationAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.arn


class InboundConnectorApplicationAssociationSummary(TypedDict, closed=True):
    access_control_application_arn: "capo_quicksight.types.arn.Arn"
    """<p>The ARN of the associated access control application.</p>"""
    created_time: "datetime.datetime"
    """<p>The time when the association was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorApplicationAssociationSummary) -> dict:
    out: dict = {}
    out["AccessControlApplicationArn"] = value["access_control_application_arn"]
    import capo_quicksight.types._prelude.timestamp

    out["CreatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_time"]
    )
    return out


def deserialize_json(data: dict) -> InboundConnectorApplicationAssociationSummary:
    out: InboundConnectorApplicationAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("AccessControlApplicationArn") is not None:
        out["access_control_application_arn"] = data["AccessControlApplicationArn"]
    else:
        out["access_control_application_arn"] = ""
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_time"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
