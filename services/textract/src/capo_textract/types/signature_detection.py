"""Generated from Smithy shape ``com.amazonaws.textract#SignatureDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.geometry
    import capo_textract.types.percent


class SignatureDetection(TypedDict, closed=True):
    confidence: NotRequired["capo_textract.types.percent.Percent"]
    """<p>The confidence, from 0 to 100, in the predicted values for a detected signature.</p>"""
    geometry: NotRequired["capo_textract.types.geometry.Geometry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SignatureDetection:
    out: SignatureDetection = {}  # type: ignore[typeddict-item]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Geometry") is not None:
        import capo_textract.types.geometry

        out["geometry"] = capo_textract.types.geometry._deserialize_aws_json_1_1(
            data["Geometry"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SignatureDetection:
    out: SignatureDetection = {}  # type: ignore[typeddict-item]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Geometry") is not None:
        import capo_textract.types.geometry

        out["geometry"] = capo_textract.types.geometry._deserialize_cbor(
            data["Geometry"]
        )
    return out
