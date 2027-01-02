"""Generated from Smithy shape ``com.amazonaws.voiceid#DescribeFraudsterRegistrationJobResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.fraudster_registration_job


class DescribeFraudsterRegistrationJobResponse(TypedDict, closed=True):
    job: NotRequired[
        "capo_voice_id.types.fraudster_registration_job.FraudsterRegistrationJob"
    ]
    """<p>Contains details about the specified fraudster registration job.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeFraudsterRegistrationJobResponse:
    out: DescribeFraudsterRegistrationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Job") is not None:
        import capo_voice_id.types.fraudster_registration_job

        out["job"] = (
            capo_voice_id.types.fraudster_registration_job._deserialize_aws_json_1_0(
                data["Job"]
            )
        )
    return out


def _redact_sensitive(
    value: DescribeFraudsterRegistrationJobResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job" in value:
        import capo_voice_id.types.fraudster_registration_job

        out["job"] = capo_voice_id.types.fraudster_registration_job._redact_sensitive(
            value["job"]
        )
    return out
