"""Generated from Smithy shape ``com.amazonaws.sesv2#GetHealthResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.health_score
    import capo_sesv2.types.health_status
    import capo_sesv2.types.health_vital_list
    import capo_sesv2.types.timestamp


class GetHealthResponse(TypedDict, closed=True):
    score: NotRequired["capo_sesv2.types.health_score.HealthScore"]
    """<p>The health score, out of 100. It is the sum of the vitals' scores, and the vitals' <code>MaxScore</code> values add up to 100 when fully scored. Absent when Amazon SES has no account health score to report.</p>"""
    status: "capo_sesv2.types.health_status.HealthStatus"
    """<p>The account health status. Amazon SES returns <code>HEALTHY</code>, <code>INFO</code>, <code>WARNING</code>, or <code>INSUFFICIENT_DATA</code>.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time when Amazon SES last updated the health of the account.</p>"""
    vitals: "capo_sesv2.types.health_vital_list.HealthVitalList"
    """<p>The deliverability categories that make up your account health score.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetHealthResponse) -> dict:
    out: dict = {}
    if "score" in value:
        out["Score"] = value["score"]
    import capo_sesv2.types.health_status

    out["Status"] = capo_sesv2.types.health_status.serialize_json(value["status"])
    if "last_updated_timestamp" in value:
        import capo_sesv2.types.timestamp

        out["LastUpdatedTimestamp"] = capo_sesv2.types.timestamp.serialize_json(
            value["last_updated_timestamp"]
        )
    import capo_sesv2.types.health_vital_list

    out["Vitals"] = capo_sesv2.types.health_vital_list.serialize_json(value["vitals"])
    return out


def deserialize_json(data: dict) -> GetHealthResponse:
    out: GetHealthResponse = {}  # type: ignore[typeddict-item]
    if data.get("Score") is not None:
        out["score"] = data["Score"]
    if data.get("Status") is not None:
        import capo_sesv2.types.health_status

        out["status"] = capo_sesv2.types.health_status.deserialize_json(data["Status"])
    else:
        import typing

        out["status"] = typing.cast("capo_sesv2.types.health_status.HealthStatus", "")
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp.deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    if data.get("Vitals") is not None:
        import capo_sesv2.types.health_vital_list

        out["vitals"] = capo_sesv2.types.health_vital_list.deserialize_json(
            data["Vitals"]
        )
    else:
        out["vitals"] = []
    return out
