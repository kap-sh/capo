"""Generated from Smithy shape ``com.amazonaws.iam#DeleteSAMLProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type


class DeleteSAMLProviderRequest(TypedDict, closed=True):
    saml_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the SAML provider to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteSAMLProviderRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}SAMLProviderArn", str(value["saml_provider_arn"])))
