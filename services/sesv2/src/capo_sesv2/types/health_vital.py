"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthVital``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.health_issue_list
    import capo_sesv2.types.health_score
    import capo_sesv2.types.health_status
    import capo_sesv2.types.health_status_reason
    import capo_sesv2.types.health_vital_name


class HealthVital(TypedDict, closed=True):
    vital_name: "capo_sesv2.types.health_vital_name.HealthVitalName"
    """<p>The name of the vital: <code>READINESS</code>, <code>DELIVERY</code>, or <code>ENGAGEMENT</code>.</p>"""
    status: "capo_sesv2.types.health_status.HealthStatus"
    """<p>The status of the vital. Amazon SES returns <code>HEALTHY</code>, <code>WARNING</code>, or <code>INSUFFICIENT_DATA</code>.</p>"""
    reason: NotRequired["capo_sesv2.types.health_status_reason.HealthStatusReason"]
    """<p>When present, explains why the vital has the status <code>INSUFFICIENT_DATA</code>.</p>"""
    score: NotRequired["capo_sesv2.types.health_score.HealthScore"]
    """<p>The current score for this vital. Absent when <code>Status</code> is <code>INSUFFICIENT_DATA</code>.</p>"""
    max_score: NotRequired["capo_sesv2.types.health_score.HealthScore"]
    """<p>The maximum possible score for this vital. For a scored vital, the difference between <code>MaxScore</code> and <code>Score</code> is the total points deducted by its issues.</p>"""
    issues: "capo_sesv2.types.health_issue_list.HealthIssueList"
    """<p>The issues that lower the vital, one entry for each problem.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: HealthVital) -> dict:
    out: dict = {}
    import capo_sesv2.types.health_vital_name

    out["VitalName"] = capo_sesv2.types.health_vital_name.serialize_json(
        value["vital_name"]
    )
    import capo_sesv2.types.health_status

    out["Status"] = capo_sesv2.types.health_status.serialize_json(value["status"])
    if "reason" in value:
        import capo_sesv2.types.health_status_reason

        out["Reason"] = capo_sesv2.types.health_status_reason.serialize_json(
            value["reason"]
        )
    if "score" in value:
        out["Score"] = value["score"]
    if "max_score" in value:
        out["MaxScore"] = value["max_score"]
    import capo_sesv2.types.health_issue_list

    out["Issues"] = capo_sesv2.types.health_issue_list.serialize_json(value["issues"])
    return out


def deserialize_json(data: dict) -> HealthVital:
    out: HealthVital = {}  # type: ignore[typeddict-item]
    if data.get("VitalName") is not None:
        import capo_sesv2.types.health_vital_name

        out["vital_name"] = capo_sesv2.types.health_vital_name.deserialize_json(
            data["VitalName"]
        )
    else:
        import typing

        out["vital_name"] = typing.cast(
            "capo_sesv2.types.health_vital_name.HealthVitalName", ""
        )
    if data.get("Status") is not None:
        import capo_sesv2.types.health_status

        out["status"] = capo_sesv2.types.health_status.deserialize_json(data["Status"])
    else:
        import typing

        out["status"] = typing.cast("capo_sesv2.types.health_status.HealthStatus", "")
    if data.get("Reason") is not None:
        import capo_sesv2.types.health_status_reason

        out["reason"] = capo_sesv2.types.health_status_reason.deserialize_json(
            data["Reason"]
        )
    if data.get("Score") is not None:
        out["score"] = data["Score"]
    if data.get("MaxScore") is not None:
        out["max_score"] = data["MaxScore"]
    if data.get("Issues") is not None:
        import capo_sesv2.types.health_issue_list

        out["issues"] = capo_sesv2.types.health_issue_list.deserialize_json(
            data["Issues"]
        )
    else:
        out["issues"] = []
    return out
