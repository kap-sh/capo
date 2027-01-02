"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#SNOMEDCTTrait``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.float
    import capo_comprehendmedical.types.snomedct_trait_name


class SNOMEDCTTrait(TypedDict, closed=True):
    name: NotRequired[
        "capo_comprehendmedical.types.snomedct_trait_name.SNOMEDCTTraitName"
    ]
    """<p> The name or contextual description of a detected trait. </p>"""
    score: NotRequired["capo_comprehendmedical.types.float.Float"]
    """<p> The level of confidence that Amazon Comprehend Medical has in the accuracy of a detected trait. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SNOMEDCTTrait:
    out: SNOMEDCTTrait = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_comprehendmedical.types.snomedct_trait_name

        out["name"] = (
            capo_comprehendmedical.types.snomedct_trait_name._deserialize_aws_json_1_1(
                data["Name"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SNOMEDCTTrait:
    out: SNOMEDCTTrait = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_comprehendmedical.types.snomedct_trait_name

        out["name"] = (
            capo_comprehendmedical.types.snomedct_trait_name._deserialize_cbor(
                data["Name"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    return out
