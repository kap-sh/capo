"""Generated from Smithy shape ``com.amazonaws.coda#DeletePackageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.package_arn


class DeletePackageInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    package_arn: "capo_coda.types.package_arn.PackageArn"
    """<p>The ARN of the package to delete.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DeletePackageInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["PackageArn"] = value["package_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> DeletePackageInput:
    out: DeletePackageInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("PackageArn") is not None:
        out["package_arn"] = data["PackageArn"]
    else:
        out["package_arn"] = ""
    return out
