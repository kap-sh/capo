"""Generated from Smithy shape ``com.amazonaws.healthlake#NlpConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.nlp_status


class NlpConfiguration(TypedDict, closed=True):
    status: NotRequired["capo_healthlake.types.nlp_status.NlpStatus"]
    """<p>The status of the NLP configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NlpConfiguration) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_healthlake.types.nlp_status

        out["Status"] = capo_healthlake.types.nlp_status._serialize_aws_json_1_0(
            value["status"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> NlpConfiguration:
    out: NlpConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_healthlake.types.nlp_status

        out["status"] = capo_healthlake.types.nlp_status._deserialize_aws_json_1_0(
            data["Status"]
        )
    return out
