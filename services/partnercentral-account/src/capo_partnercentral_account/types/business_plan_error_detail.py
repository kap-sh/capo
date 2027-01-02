"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_validation_code


class BusinessPlanErrorDetail(TypedDict, closed=True):
    reason: "capo_partnercentral_account.types.business_validation_code.BusinessValidationCode"
    """<p>The reason code for the failure.</p>"""
    name: NotRequired["str"]
    """<p>The name of the request field that caused the failure, such as <code>FileUrl</code>. The response doesn't include this field if the failure isn't about one field.</p>"""
    message: "str"
    """<p>A description of the failure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BusinessPlanErrorDetail:
    out: BusinessPlanErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("Reason") is not None:
        import capo_partnercentral_account.types.business_validation_code

        out["reason"] = (
            capo_partnercentral_account.types.business_validation_code._deserialize_aws_json_1_0(
                data["Reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_partnercentral_account.types.business_validation_code.BusinessValidationCode",
            "",
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
