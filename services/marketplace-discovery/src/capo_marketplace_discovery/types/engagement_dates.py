"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#EngagementDates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class EngagementDates(TypedDict, closed=True):
    start_date: "datetime.datetime"
    """<p>The implementation start date.</p>"""
    completion_date: NotRequired["datetime.datetime"]
    """<p>The implementation completion date. The service omits this field for an engagement in progress.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EngagementDates) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types._prelude.timestamp

    out["startDate"] = (
        capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
            value["start_date"]
        )
    )
    if "completion_date" in value:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["completionDate"] = (
            capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
                value["completion_date"]
            )
        )
    return out


def deserialize_json(data: dict) -> EngagementDates:
    out: EngagementDates = {}  # type: ignore[typeddict-item]
    if data.get("startDate") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["start_date"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["startDate"]
            )
        )
    else:
        import datetime

        out["start_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("completionDate") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["completion_date"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["completionDate"]
            )
        )
    return out
