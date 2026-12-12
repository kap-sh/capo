"""Generated from Smithy shape ``com.amazonaws.ec2#GetAwsOrganizationsFeatureStateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.aws_organizations_feature
    import capo_ec2.types.aws_organizations_feature_state_value


class GetAwsOrganizationsFeatureStateResult(TypedDict, closed=True):
    feature: NotRequired[
        "capo_ec2.types.aws_organizations_feature.AwsOrganizationsFeature"
    ]
    """<p>The feature whose state is returned.</p>"""
    state: NotRequired[
        "capo_ec2.types.aws_organizations_feature_state_value.AwsOrganizationsFeatureStateValue"
    ]
    """<p>The state of the feature in the specified Amazon Web Services Region.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: GetAwsOrganizationsFeatureStateResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "feature" in value:
        import capo_ec2.types.aws_organizations_feature

        capo_ec2.types.aws_organizations_feature.serialize_ec2_query(
            value["feature"], pairs, f"{key_prefix}Feature"
        )
    if "state" in value:
        import capo_ec2.types.aws_organizations_feature_state_value

        capo_ec2.types.aws_organizations_feature_state_value.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )


def deserialize_ec2_query(el: Element) -> GetAwsOrganizationsFeatureStateResult:
    out: GetAwsOrganizationsFeatureStateResult = {}  # type: ignore[typeddict-item]
    child_feature = el.find("feature")
    if child_feature is not None:
        import capo_ec2.types.aws_organizations_feature

        out["feature"] = capo_ec2.types.aws_organizations_feature.deserialize_ec2_query(
            child_feature
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.aws_organizations_feature_state_value

        out["state"] = (
            capo_ec2.types.aws_organizations_feature_state_value.deserialize_ec2_query(
                child_state
            )
        )
    return out
