"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreSignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.score_signal_details
    import capo_resiliencehubv2.types.score_signal_name
    import capo_resiliencehubv2.types.score_signal_status


class ScoreSignal(TypedDict, closed=True):
    name: "capo_resiliencehubv2.types.score_signal_name.ScoreSignalName"
    """<p>The name of the signal.</p>"""
    weight: "int"
    """<p>The weight of the signal in the resilience score.</p>"""
    status: "capo_resiliencehubv2.types.score_signal_status.ScoreSignalStatus"
    """<p>The status of the signal.</p>"""
    sub_score: NotRequired["float"]
    """<p>The sub-score of the signal, from 0 to 100.</p>"""
    details: NotRequired[
        "capo_resiliencehubv2.types.score_signal_details.ScoreSignalDetails"
    ]
    """<p>The data behind the sub-score of the signal.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ScoreSignal) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.score_signal_name

    out["name"] = capo_resiliencehubv2.types.score_signal_name.serialize_json(
        value["name"]
    )
    out["weight"] = value["weight"]
    import capo_resiliencehubv2.types.score_signal_status

    out["status"] = capo_resiliencehubv2.types.score_signal_status.serialize_json(
        value["status"]
    )
    if "sub_score" in value:
        out["subScore"] = (
            "NaN"
            if value["sub_score"] != value["sub_score"]
            else "Infinity"
            if value["sub_score"] == float("inf")
            else "-Infinity"
            if value["sub_score"] == float("-inf")
            else value["sub_score"]
        )
    if "details" in value:
        import capo_resiliencehubv2.types.score_signal_details

        out["details"] = capo_resiliencehubv2.types.score_signal_details.serialize_json(
            value["details"]
        )
    return out


def deserialize_json(data: dict) -> ScoreSignal:
    out: ScoreSignal = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_resiliencehubv2.types.score_signal_name

        out["name"] = capo_resiliencehubv2.types.score_signal_name.deserialize_json(
            data["name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_resiliencehubv2.types.score_signal_name.ScoreSignalName", ""
        )
    if data.get("weight") is not None:
        out["weight"] = data["weight"]
    else:
        out["weight"] = 0
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.score_signal_status

        out["status"] = capo_resiliencehubv2.types.score_signal_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_resiliencehubv2.types.score_signal_status.ScoreSignalStatus", ""
        )
    if data.get("subScore") is not None:
        out["sub_score"] = float(data["subScore"])
    if data.get("details") is not None:
        import capo_resiliencehubv2.types.score_signal_details

        out["details"] = (
            capo_resiliencehubv2.types.score_signal_details.deserialize_json(
                data["details"]
            )
        )
    return out
