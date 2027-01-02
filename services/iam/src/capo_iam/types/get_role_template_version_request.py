"""Generated from Smithy shape ``com.amazonaws.iam#GetRoleTemplateVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.minor_version_type


class GetRoleTemplateVersionRequest(TypedDict, closed=True):
    template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the role template whose version you want to retrieve.</p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    minor_version: NotRequired["capo_iam.types.minor_version_type.minorVersionType"]
    """<p>The minor version of the role template to retrieve. If you do not specify a minor version, the service returns the template's default minor version.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetRoleTemplateVersionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TemplateArn", str(value["template_arn"])))
    if "minor_version" in value:
        pairs.append((f"{key_prefix}MinorVersion", str(value["minor_version"])))
