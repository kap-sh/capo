"""Generated from Smithy shape ``com.amazonaws.ec2#GetAwsOrganizationsFeatureStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.aws_organizations_feature
    import capo_ec2.types.boolean


class GetAwsOrganizationsFeatureStateRequest(TypedDict, closed=True):
    feature: NotRequired[
        "capo_ec2.types.aws_organizations_feature.AwsOrganizationsFeature"
    ]
    """<p>The feature to check, for example <code>image-organization-path-stamping</code>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: GetAwsOrganizationsFeatureStateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "feature" in value:
        import capo_ec2.types.aws_organizations_feature

        capo_ec2.types.aws_organizations_feature._serialize_ec2_query(
            value["feature"], pairs, f"{key_prefix}Feature"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
