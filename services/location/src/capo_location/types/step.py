"""Generated from Smithy shape ``com.amazonaws.location#Step``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.position
    import capo_location.types.sensitive_double


class Step(TypedDict, closed=True):
    start_position: "capo_location.types.position.Position"
    """<p>The starting position of a step. If the position is the first step in the leg, this position is the same as the start position of the leg.</p>"""
    end_position: "capo_location.types.position.Position"
    """<p>The end position of a step. If the position the last step in the leg, this position is the same as the end position of the leg.</p>"""
    distance: "capo_location.types.sensitive_double.SensitiveDouble"
    """<p>The travel distance between the step's <code>StartPosition</code> and <code>EndPosition</code>.</p>"""
    duration_seconds: "capo_location.types.sensitive_double.SensitiveDouble"
    """<p>The estimated travel time, in seconds, from the step's <code>StartPosition</code> to the <code>EndPosition</code>. . The travel mode and departure time that you specify in the request determines the calculated time.</p>"""
    geometry_offset: NotRequired["int"]
    """<p>Represents the start position, or index, in a sequence of steps within the leg's line string geometry. For example, the index of the first step in a leg geometry is <code>0</code>. </p> <p>Included in the response for queries that set <code>IncludeLegGeometry</code> to <code>True</code>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Step:
    out: Step = {}  # type: ignore[typeddict-item]
    if data.get("StartPosition") is not None:
        import capo_location.types.position

        out["start_position"] = capo_location.types.position._deserialize_json(
            data["StartPosition"]
        )
    else:
        out["start_position"] = []
    if data.get("EndPosition") is not None:
        import capo_location.types.position

        out["end_position"] = capo_location.types.position._deserialize_json(
            data["EndPosition"]
        )
    else:
        out["end_position"] = []
    if data.get("Distance") is not None:
        out["distance"] = float(data["Distance"])
    else:
        out["distance"] = 0.0
    if data.get("DurationSeconds") is not None:
        out["duration_seconds"] = float(data["DurationSeconds"])
    else:
        out["duration_seconds"] = 0.0
    if data.get("GeometryOffset") is not None:
        out["geometry_offset"] = data["GeometryOffset"]
    return out


def _redact_sensitive(value: Step) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "start_position" in value:
        out["start_position"] = "*** Sensitive Data Redacted ***"
    if "end_position" in value:
        out["end_position"] = "*** Sensitive Data Redacted ***"
    if "distance" in value:
        out["distance"] = "*** Sensitive Data Redacted ***"
    if "duration_seconds" in value:
        out["duration_seconds"] = "*** Sensitive Data Redacted ***"
    return out
