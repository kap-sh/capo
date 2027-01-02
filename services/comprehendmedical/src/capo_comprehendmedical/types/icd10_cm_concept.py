"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#ICD10CMConcept``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.float
    import capo_comprehendmedical.types.string


class ICD10CMConcept(TypedDict, closed=True):
    description: NotRequired["capo_comprehendmedical.types.string.String"]
    """<p>The long description of the ICD-10-CM code in the ontology.</p>"""
    code: NotRequired["capo_comprehendmedical.types.string.String"]
    """<p>The ICD-10-CM code that identifies the concept found in the knowledge base from the Centers for Disease Control.</p>"""
    score: NotRequired["capo_comprehendmedical.types.float.Float"]
    """<p>The level of confidence that Amazon Comprehend Medical has that the entity is accurately linked to an ICD-10-CM concept.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ICD10CMConcept:
    out: ICD10CMConcept = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ICD10CMConcept:
    out: ICD10CMConcept = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out
