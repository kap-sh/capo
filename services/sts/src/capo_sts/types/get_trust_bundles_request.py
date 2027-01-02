"""Generated from Smithy shape ``com.amazonaws.sts#GetTrustBundlesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sts.types.arn_type


class GetTrustBundlesRequest(TypedDict, closed=True):
    provider_arn: "capo_sts.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider. The ARN of a provider that an account owns contains the account ID, and the ARN of a provider that an organization owns contains the organization ID in place of the account ID. For example:</p> <ul> <li> <p> <code>arn:aws:iam::444455556666:workload-identity-provider/provider-id</code> </p> </li> <li> <p> <code>arn:aws:iam::o-a1b2c3d4e5:workload-identity-provider/provider-id</code> </p> </li> </ul> <p>If the value isn't a valid workload identity provider ARN, the request fails with a validation error.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetTrustBundlesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ProviderArn", str(value["provider_arn"])))
