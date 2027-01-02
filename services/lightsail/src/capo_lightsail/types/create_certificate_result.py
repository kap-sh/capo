"""Generated from Smithy shape ``com.amazonaws.lightsail#CreateCertificateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_summary
    import capo_lightsail.types.operation_list


class CreateCertificateResult(TypedDict, closed=True):
    certificate: NotRequired[
        "capo_lightsail.types.certificate_summary.CertificateSummary"
    ]
    """<p>An object that describes the certificate created.</p>"""
    operations: NotRequired["capo_lightsail.types.operation_list.OperationList"]
    """<p>An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCertificateResult:
    out: CreateCertificateResult = {}  # type: ignore[typeddict-item]
    if data.get("certificate") is not None:
        import capo_lightsail.types.certificate_summary

        out["certificate"] = (
            capo_lightsail.types.certificate_summary._deserialize_aws_json_1_1(
                data["certificate"]
            )
        )
    if data.get("operations") is not None:
        import capo_lightsail.types.operation_list

        out["operations"] = (
            capo_lightsail.types.operation_list._deserialize_aws_json_1_1(
                data["operations"]
            )
        )
    return out
