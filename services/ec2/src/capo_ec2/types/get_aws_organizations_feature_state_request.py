"""Generated from Smithy shape ``com.amazonaws.ec2#GetAwsOrganizationsFeatureStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
    value: GetAwsOrganizationsFeatureStateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "feature" in value:
        import capo_ec2.types.aws_organizations_feature

        capo_ec2.types.aws_organizations_feature.serialize_ec2_query(
            value["feature"], pairs, f"{key_prefix}Feature"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))


def deserialize_ec2_query(el: Element) -> GetAwsOrganizationsFeatureStateRequest:
    out: GetAwsOrganizationsFeatureStateRequest = {}  # type: ignore[typeddict-item]
    child_feature = el.find("Feature")
    if child_feature is not None:
        import capo_ec2.types.aws_organizations_feature

        out["feature"] = capo_ec2.types.aws_organizations_feature.deserialize_ec2_query(
            child_feature
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    return out
