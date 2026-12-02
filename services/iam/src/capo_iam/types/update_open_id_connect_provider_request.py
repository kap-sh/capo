"""Generated from Smithy shape ``com.amazonaws.iam#UpdateOpenIDConnectProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.boolean_type
    import capo_iam.types.context_provider
    import capo_iam.types.identity_center_instance_arn_type


class UpdateOpenIDConnectProviderRequest(TypedDict, closed=True):
    open_id_connect_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the IAM OIDC provider resource object to update. You can get a list of OIDC provider resource ARNs by using the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListOpenIDConnectProviders.html">ListOpenIDConnectProviders</a> operation.</p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    context_provider: NotRequired["capo_iam.types.context_provider.ContextProvider"]
    """<p>The trusted identity propagation context provider configuration to set on the OIDC provider. This configuration defines the subject mapping and the source-to-target key mappings that are used when trusted context is injected. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html">ContextProvider</a>.</p> <p>To remove the existing context provider instead of replacing it, use <code>RemoveContextProvider</code>. Do not specify both <code>ContextProvider</code> and <code>RemoveContextProvider</code> in the same request.</p>"""
    identity_center_instance_arn: NotRequired[
        "capo_iam.types.identity_center_instance_arn_type.identityCenterInstanceArnType"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity Center instance to associate with the OIDC provider.</p> <p>For the format, see <a href="https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html">InstanceMetadata</a> in the <i>IAM Identity Center API Reference</i>.</p> <p>To disassociate the currently associated instance instead of changing it, use <code>RemoveIdentityCenterInstance</code>. Do not specify both <code>IdentityCenterInstanceArn</code> and <code>RemoveIdentityCenterInstance</code> in the same request.</p>"""
    remove_context_provider: NotRequired["capo_iam.types.boolean_type.booleanType"]
    """<p>Specifies whether to remove the existing context provider configuration from the OIDC provider. Set this value to <code>true</code> to remove the context provider.</p> <p>This parameter is mutually exclusive with <code>ContextProvider</code>. In a single request, specify either a new <code>ContextProvider</code> value or <code>RemoveContextProvider</code>, but not both.</p>"""
    remove_identity_center_instance: NotRequired[
        "capo_iam.types.boolean_type.booleanType"
    ]
    """<p>Specifies whether to disassociate the IAM Identity Center instance from the OIDC provider. Set this value to <code>true</code> to remove the association.</p> <p>This parameter is mutually exclusive with <code>IdentityCenterInstanceArn</code>. In a single request, specify either a new <code>IdentityCenterInstanceArn</code> value or <code>RemoveIdentityCenterInstance</code>, but not both.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: UpdateOpenIDConnectProviderRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}OpenIDConnectProviderArn",
            str(value["open_id_connect_provider_arn"]),
        )
    )
    if "context_provider" in value:
        import capo_iam.types.context_provider

        capo_iam.types.context_provider.serialize_query(
            value["context_provider"], pairs, f"{key_prefix}ContextProvider"
        )
    if "identity_center_instance_arn" in value:
        pairs.append(
            (
                f"{key_prefix}IdentityCenterInstanceArn",
                str(value["identity_center_instance_arn"]),
            )
        )
    if "remove_context_provider" in value:
        pairs.append(
            (
                f"{key_prefix}RemoveContextProvider",
                "true" if value["remove_context_provider"] else "false",
            )
        )
    if "remove_identity_center_instance" in value:
        pairs.append(
            (
                f"{key_prefix}RemoveIdentityCenterInstance",
                "true" if value["remove_identity_center_instance"] else "false",
            )
        )


def deserialize_query(el: Element) -> UpdateOpenIDConnectProviderRequest:
    out: UpdateOpenIDConnectProviderRequest = {}  # type: ignore[typeddict-item]
    child_open_id_connect_provider_arn = el.find("OpenIDConnectProviderArn")
    if child_open_id_connect_provider_arn is not None:
        out["open_id_connect_provider_arn"] = str(
            child_open_id_connect_provider_arn.text or ""
        )
    else:
        out["open_id_connect_provider_arn"] = ""
    child_context_provider = el.find("ContextProvider")
    if child_context_provider is not None:
        import capo_iam.types.context_provider

        out["context_provider"] = capo_iam.types.context_provider.deserialize_query(
            child_context_provider
        )
    child_identity_center_instance_arn = el.find("IdentityCenterInstanceArn")
    if child_identity_center_instance_arn is not None:
        out["identity_center_instance_arn"] = str(
            child_identity_center_instance_arn.text or ""
        )
    child_remove_context_provider = el.find("RemoveContextProvider")
    if child_remove_context_provider is not None:
        out["remove_context_provider"] = (
            child_remove_context_provider.text or ""
        ).lower() == "true"
    child_remove_identity_center_instance = el.find("RemoveIdentityCenterInstance")
    if child_remove_identity_center_instance is not None:
        out["remove_identity_center_instance"] = (
            child_remove_identity_center_instance.text or ""
        ).lower() == "true"
    return out
