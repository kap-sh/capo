"""Generated from Smithy shape ``com.amazonaws.rekognition#ChallengePreference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.challenge_type
    import capo_rekognition.types.versions


class ChallengePreference(TypedDict, closed=True):
    type: "capo_rekognition.types.challenge_type.ChallengeType"
    """<p>The types of challenges that have been selected for the Face Liveness session.</p>"""
    versions: NotRequired["capo_rekognition.types.versions.Versions"]
    """<p>The version of the challenges that have been selected for the Face Liveness session.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChallengePreference) -> dict:
    out: dict = {}
    import capo_rekognition.types.challenge_type

    out["Type"] = capo_rekognition.types.challenge_type._serialize_aws_json_1_1(
        value["type"]
    )
    if "versions" in value:
        import capo_rekognition.types.versions

        out["Versions"] = capo_rekognition.types.versions._serialize_aws_json_1_1(
            value["versions"]
        )
    return out
