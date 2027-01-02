"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#Trait``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.attribute_name
    import capo_comprehendmedical.types.float


class Trait(TypedDict, closed=True):
    name: NotRequired["capo_comprehendmedical.types.attribute_name.AttributeName"]
    """<p> Provides a name or contextual description about the trait. </p>"""
    score: NotRequired["capo_comprehendmedical.types.float.Float"]
    """<p> The level of confidence that Amazon Comprehend Medical has in the accuracy of this trait.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Trait:
    out: Trait = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_comprehendmedical.types.attribute_name

        out["name"] = (
            capo_comprehendmedical.types.attribute_name._deserialize_aws_json_1_1(
                data["Name"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Trait:
    out: Trait = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_comprehendmedical.types.attribute_name

        out["name"] = capo_comprehendmedical.types.attribute_name._deserialize_cbor(
            data["Name"]
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out
