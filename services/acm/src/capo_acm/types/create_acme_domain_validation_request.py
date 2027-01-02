"""Generated from Smithy shape ``com.amazonaws.acm#CreateAcmeDomainValidationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_endpoint_arn
    import capo_acm.types.domain_name
    import capo_acm.types.prevalidation_options
    import capo_acm.types.tag_list


class CreateAcmeDomainValidationRequest(TypedDict, closed=True):
    idempotency_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn"
    """<p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>"""
    domain_name: "capo_acm.types.domain_name.DomainName"
    """<p>The domain name to validate.</p>"""
    prevalidation_options: "capo_acm.types.prevalidation_options.PrevalidationOptions"
    """<p>The prevalidation options for the domain.</p>"""
    tags: NotRequired["capo_acm.types.tag_list.TagList"]
    """<p>One or more tags to associate with the domain validation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAcmeDomainValidationRequest) -> dict:
    out: dict = {}
    if "idempotency_token" in value:
        out["IdempotencyToken"] = value["idempotency_token"]
    out["AcmeEndpointArn"] = value["acme_endpoint_arn"]
    out["DomainName"] = value["domain_name"]
    import capo_acm.types.prevalidation_options

    out["PrevalidationOptions"] = (
        capo_acm.types.prevalidation_options._serialize_aws_json_1_1(
            value["prevalidation_options"]
        )
    )
    if "tags" in value:
        import capo_acm.types.tag_list

        out["Tags"] = capo_acm.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out
