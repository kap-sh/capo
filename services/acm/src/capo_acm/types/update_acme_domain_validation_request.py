"""Generated from Smithy shape ``com.amazonaws.acm#UpdateAcmeDomainValidationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_domain_validation_arn
    import capo_acm.types.prevalidation_options


class UpdateAcmeDomainValidationRequest(TypedDict, closed=True):
    acme_domain_validation_arn: (
        "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn"
    )
    """<p>The Amazon Resource Name (ARN) of the ACME domain validation to update.</p>"""
    prevalidation_options: NotRequired[
        "capo_acm.types.prevalidation_options.PrevalidationOptions"
    ]
    """<p>The updated prevalidation options.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAcmeDomainValidationRequest) -> dict:
    out: dict = {}
    out["AcmeDomainValidationArn"] = value["acme_domain_validation_arn"]
    if "prevalidation_options" in value:
        import capo_acm.types.prevalidation_options

        out["PrevalidationOptions"] = (
            capo_acm.types.prevalidation_options._serialize_aws_json_1_1(
                value["prevalidation_options"]
            )
        )
    return out
