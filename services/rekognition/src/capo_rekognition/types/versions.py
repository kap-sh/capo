"""Generated from Smithy shape ``com.amazonaws.rekognition#Versions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.version


class Versions(TypedDict, closed=True):
    minimum: NotRequired["capo_rekognition.types.version.Version"]
    """<p>The desired minimum version for the challenge.</p>"""
    maximum: NotRequired["capo_rekognition.types.version.Version"]
    """<p>The desired maximum version for the challenge.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Versions) -> dict:
    out: dict = {}
    if "minimum" in value:
        out["Minimum"] = value["minimum"]
    if "maximum" in value:
        out["Maximum"] = value["maximum"]
    return out
