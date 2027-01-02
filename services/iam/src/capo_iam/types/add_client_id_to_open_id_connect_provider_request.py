"""Generated from Smithy shape ``com.amazonaws.iam#AddClientIDToOpenIDConnectProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.client_id_type


class AddClientIDToOpenIDConnectProviderRequest(TypedDict, closed=True):
    open_id_connect_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the IAM OpenID Connect (OIDC) provider resource to add the client ID to. You can get a list of OIDC provider ARNs by using the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html">ListOpenIDConnectProviders</a> operation.</p>"""
    client_id: "capo_iam.types.client_id_type.clientIDType"
    """<p>The client ID (also known as audience) to add to the IAM OpenID Connect provider resource.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddClientIDToOpenIDConnectProviderRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}OpenIDConnectProviderArn",
            str(value["open_id_connect_provider_arn"]),
        )
    )
    pairs.append((f"{key_prefix}ClientID", str(value["client_id"])))
