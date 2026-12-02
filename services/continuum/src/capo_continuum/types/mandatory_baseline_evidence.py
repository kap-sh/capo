"""Generated from Smithy shape ``com.amazonaws.continuum#MandatoryBaselineEvidence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.managed_policy_arn
    import capo_continuum.types.vulnerability_id_list


class MandatoryBaselineEvidence(TypedDict, closed=True):
    baseline_arn: "capo_continuum.types.managed_policy_arn.ManagedPolicyArn"
    """<p>The ARN of the service-managed policy that matched.</p>"""
    vulnerability_ids: NotRequired[
        "capo_continuum.types.vulnerability_id_list.VulnerabilityIdList"
    ]
    """<p>The vulnerability IDs that Amazon Inspector associated with the package at evaluation time, returned unchanged. The list doesn't say which ID caused the malicious verdict. Pass any of them to GetVulnerability.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: MandatoryBaselineEvidence) -> dict:
    out: dict = {}
    out["baselineArn"] = value["baseline_arn"]
    if "vulnerability_ids" in value:
        import capo_continuum.types.vulnerability_id_list

        out["vulnerabilityIds"] = (
            capo_continuum.types.vulnerability_id_list.serialize_json(
                value["vulnerability_ids"]
            )
        )
    return out


def deserialize_json(data: dict) -> MandatoryBaselineEvidence:
    out: MandatoryBaselineEvidence = {}  # type: ignore[typeddict-item]
    if data.get("baselineArn") is not None:
        out["baseline_arn"] = data["baselineArn"]
    else:
        out["baseline_arn"] = ""
    if data.get("vulnerabilityIds") is not None:
        import capo_continuum.types.vulnerability_id_list

        out["vulnerability_ids"] = (
            capo_continuum.types.vulnerability_id_list.deserialize_json(
                data["vulnerabilityIds"]
            )
        )
    return out
