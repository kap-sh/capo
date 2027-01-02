"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#CreateBenefitApplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.benefit_application_id


class CreateBenefitApplicationOutput(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_benefits.types.benefit_application_id.BenefitApplicationId"
    ]
    """<p>The unique identifier assigned to the newly created benefit application.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the newly created benefit application.</p>"""
    revision: NotRequired["str"]
    """<p>The initial revision number of the newly created benefit application.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateBenefitApplicationOutput:
    out: CreateBenefitApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Revision") is not None:
        out["revision"] = data["Revision"]
    return out
