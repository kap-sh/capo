"""Generated from Smithy shape ``com.amazonaws.iam#PolicyUsageType``."""

from typing import Literal, TypeAlias

"""<p>The policy usage type that indicates whether the policy is used as a permissions policy or as the permissions boundary for an entity.</p> <p>For more information about permissions boundaries, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html">Permissions boundaries for IAM identities </a> in the <i>IAM User Guide</i>.</p>"""
PolicyUsageType: TypeAlias = Literal[
    "PermissionsPolicy",
    "PermissionsBoundary",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PolicyUsageType) -> str:
    return value


def _serialize_query(
    value: PolicyUsageType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
