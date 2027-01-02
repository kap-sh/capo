"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataCreditSpecificationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2LaunchTemplateDataCreditSpecificationDetails(TypedDict, closed=True):
    cpu_credits: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The credit option for CPU usage of a T instance. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2LaunchTemplateDataCreditSpecificationDetails) -> dict:
    out: dict = {}
    if "cpu_credits" in value:
        out["CpuCredits"] = value["cpu_credits"]
    return out


def _deserialize_json(data: dict) -> AwsEc2LaunchTemplateDataCreditSpecificationDetails:
    out: AwsEc2LaunchTemplateDataCreditSpecificationDetails = {}  # type: ignore[typeddict-item]
    if data.get("CpuCredits") is not None:
        out["cpu_credits"] = data["CpuCredits"]
    return out
