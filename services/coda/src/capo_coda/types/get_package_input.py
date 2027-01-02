"""Generated from Smithy shape ``com.amazonaws.coda#GetPackageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.package_arn


class GetPackageInput(TypedDict, closed=True):
    package_arn: "capo_coda.types.package_arn.PackageArn"
    """<p>The ARN of the package to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetPackageInput) -> dict:
    out: dict = {}
    out["PackageArn"] = value["package_arn"]
    return out
