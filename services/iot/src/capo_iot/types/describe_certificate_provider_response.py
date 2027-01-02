"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCertificateProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.certificate_provider_account_default_for_operations
    import capo_iot.types.certificate_provider_arn
    import capo_iot.types.certificate_provider_function_arn
    import capo_iot.types.certificate_provider_name
    import capo_iot.types.date_type


class DescribeCertificateProviderResponse(TypedDict, closed=True):
    certificate_provider_name: NotRequired[
        "capo_iot.types.certificate_provider_name.CertificateProviderName"
    ]
    """<p>The name of the certificate provider.</p>"""
    certificate_provider_arn: NotRequired[
        "capo_iot.types.certificate_provider_arn.CertificateProviderArn"
    ]
    """<p>The ARN of the certificate provider.</p>"""
    lambda_function_arn: NotRequired[
        "capo_iot.types.certificate_provider_function_arn.CertificateProviderFunctionArn"
    ]
    """<p>The Lambda function ARN that's associated with the certificate provider.</p>"""
    account_default_for_operations: NotRequired[
        "capo_iot.types.certificate_provider_account_default_for_operations.CertificateProviderAccountDefaultForOperations"
    ]
    """<p>A list of the operations that the certificate provider will use to generate certificates. Valid value: <code>CreateCertificateFromCsr</code>.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date-time string that indicates when the certificate provider was created.</p>"""
    last_modified_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date-time string that indicates when the certificate provider was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCertificateProviderResponse:
    out: DescribeCertificateProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateProviderName") is not None:
        out["certificate_provider_name"] = data["certificateProviderName"]
    if data.get("certificateProviderArn") is not None:
        out["certificate_provider_arn"] = data["certificateProviderArn"]
    if data.get("lambdaFunctionArn") is not None:
        out["lambda_function_arn"] = data["lambdaFunctionArn"]
    if data.get("accountDefaultForOperations") is not None:
        import capo_iot.types.certificate_provider_account_default_for_operations

        out["account_default_for_operations"] = (
            capo_iot.types.certificate_provider_account_default_for_operations._deserialize_json(
                data["accountDefaultForOperations"]
            )
        )
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.date_type

        out["last_modified_date"] = capo_iot.types.date_type._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
