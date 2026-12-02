"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeDataPoint``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_outcome_entry_list


class AssessmentOutcomeDataPoint(TypedDict, closed=True):
    timestamp: "datetime.datetime"
    """<p>The start of the bucket that the point covers. When the response is the most recent score, this is the time of the assessment that produced the score.</p>"""
    outcomes: (
        "capo_assurance.types.assessment_outcome_entry_list.AssessmentOutcomeEntryList"
    )
    """<p>The scores in the bucket. At <code>FRAMEWORK</code> aggregation, this list contains one entry with no <code>controlId</code>. At <code>CONTROL</code> aggregation, it contains one entry for each control that has a score in the bucket, in ascending order of control ID. The list is never empty.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentOutcomeDataPoint) -> dict:
    out: dict = {}
    import capo_assurance.types._prelude.timestamp

    out["timestamp"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["timestamp"]
    )
    import capo_assurance.types.assessment_outcome_entry_list

    out["outcomes"] = capo_assurance.types.assessment_outcome_entry_list.serialize_cbor(
        value["outcomes"]
    )
    return out


def deserialize_cbor(data: dict) -> AssessmentOutcomeDataPoint:
    out: AssessmentOutcomeDataPoint = {}  # type: ignore[typeddict-item]
    if data.get("timestamp") is not None:
        import capo_assurance.types._prelude.timestamp

        out["timestamp"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["timestamp"]
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("outcomes") is not None:
        import capo_assurance.types.assessment_outcome_entry_list

        out["outcomes"] = (
            capo_assurance.types.assessment_outcome_entry_list.deserialize_cbor(
                data["outcomes"]
            )
        )
    else:
        out["outcomes"] = []
    return out
