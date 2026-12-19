"""Generated from Smithy shape ``com.amazonaws.continuum#CreateCodeFindingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.finding_arn
    import capo_continuum.types.finding_id
    import capo_continuum.types.finding_status
    import capo_continuum.types.finding_title


class CreateCodeFindingOutput(TypedDict, closed=True):
    finding_id: "capo_continuum.types.finding_id.FindingId"
    """<p>The identifier of the finding.</p>"""
    finding_arn: "capo_continuum.types.finding_arn.FindingArn"
    """<p>The Amazon Resource Name (ARN) of the finding.</p>"""
    title: "capo_continuum.types.finding_title.FindingTitle"
    """<p>The title.</p>"""
    status: "capo_continuum.types.finding_status.FindingStatus"
    """<p>The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED and DISCARDED are terminal states — a CONFIRMED finding is promoted into a separate Issue (not yet implemented), which owns the subsequent remediation lifecycle; the finding's own status does not change after that.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateCodeFindingOutput) -> dict:
    out: dict = {}
    out["findingId"] = value["finding_id"]
    out["findingArn"] = value["finding_arn"]
    out["title"] = value["title"]
    import capo_continuum.types.finding_status

    out["status"] = capo_continuum.types.finding_status.serialize_json(value["status"])
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> CreateCodeFindingOutput:
    out: CreateCodeFindingOutput = {}  # type: ignore[typeddict-item]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    else:
        out["finding_id"] = ""
    if data.get("findingArn") is not None:
        out["finding_arn"] = data["findingArn"]
    else:
        out["finding_arn"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("status") is not None:
        import capo_continuum.types.finding_status

        out["status"] = capo_continuum.types.finding_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.finding_status.FindingStatus", ""
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
