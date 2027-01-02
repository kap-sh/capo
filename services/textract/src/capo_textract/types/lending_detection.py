"""Generated from Smithy shape ``com.amazonaws.textract#LendingDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.geometry
    import capo_textract.types.percent
    import capo_textract.types.selection_status
    import capo_textract.types.string


class LendingDetection(TypedDict, closed=True):
    text: NotRequired["capo_textract.types.string.String"]
    """<p>The text extracted for a detected value in a lending document.</p>"""
    selection_status: NotRequired[
        "capo_textract.types.selection_status.SelectionStatus"
    ]
    """<p>The selection status of a selection element, such as an option button or check box.</p>"""
    geometry: NotRequired["capo_textract.types.geometry.Geometry"]
    confidence: NotRequired["capo_textract.types.percent.Percent"]
    """<p>The confidence level for the text of a detected value in a lending document.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LendingDetection:
    out: LendingDetection = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("SelectionStatus") is not None:
        import capo_textract.types.selection_status

        out["selection_status"] = (
            capo_textract.types.selection_status._deserialize_aws_json_1_1(
                data["SelectionStatus"]
            )
        )
    if data.get("Geometry") is not None:
        import capo_textract.types.geometry

        out["geometry"] = capo_textract.types.geometry._deserialize_aws_json_1_1(
            data["Geometry"]
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LendingDetection:
    out: LendingDetection = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("SelectionStatus") is not None:
        import capo_textract.types.selection_status

        out["selection_status"] = (
            capo_textract.types.selection_status._deserialize_cbor(
                data["SelectionStatus"]
            )
        )
    if data.get("Geometry") is not None:
        import capo_textract.types.geometry

        out["geometry"] = capo_textract.types.geometry._deserialize_cbor(
            data["Geometry"]
        )
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
