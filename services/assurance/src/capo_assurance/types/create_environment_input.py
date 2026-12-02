"""Generated from Smithy shape ``com.amazonaws.assurance#CreateEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.domain_prefix
    import capo_assurance.types.environment_description
    import capo_assurance.types.environment_name
    import capo_assurance.types.environment_scope
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_store_config
    import capo_assurance.types.kms_key_arn
    import capo_assurance.types.organizational_unit_id_list
    import capo_assurance.types.region_list
    import capo_assurance.types.tag_list


class CreateEnvironmentInput(TypedDict, closed=True):
    environment_name: "capo_assurance.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    description: NotRequired[
        "capo_assurance.types.environment_description.EnvironmentDescription"
    ]
    """<p>A description of the environment.</p>"""
    domain_prefix: NotRequired["capo_assurance.types.domain_prefix.DomainPrefix"]
    """<p>The optional custom domain prefix for the environment portal URL. The prefix must be unique within the AWS Region. If you don't specify a prefix, AWS Assurance uses the environment ID. You can't change the prefix after you create the environment.</p>"""
    operator_role: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The AWS Identity and Access Management (IAM) role that AWS Assurance assumes to issue temporary credentials to operators who use your application. You must specify this role to support operator sessions. The role's trust policy must allow the AWS Assurance service principal to call <code>sts:AssumeRole</code>.</p>"""
    identity_store: NotRequired[
        "capo_assurance.types.identity_store_config.IdentityStoreConfig"
    ]
    """<p>The identity store configuration.</p>"""
    kms_key_arn: NotRequired["capo_assurance.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of an optional AWS KMS key that encrypts evidence. The AWS Assurance service role must have <code>kms:Decrypt</code> and <code>kms:GenerateDataKey</code> permissions on this key.</p>"""
    regions: NotRequired["capo_assurance.types.region_list.RegionList"]
    """<p>The AWS Regions to evaluate across. When empty or omitted, the environment evaluates all generally available Regions in the partition. Applies to all accounts in scope.</p>"""
    environment_scope: NotRequired[
        "capo_assurance.types.environment_scope.EnvironmentScope"
    ]
    """<p>The set of AWS accounts that the new environment evaluates. If you omit the scope, AWS Assurance uses <code>SINGLE_ACCOUNT</code>. Valid values:</p> <ul> <li> <p> <code>ORGANIZATION</code> – Evaluates the member accounts in your organization in AWS Organizations. Call this operation from the management account or a delegated administrator account, with trusted access for AWS Assurance turned on.</p> </li> <li> <p> <code>SINGLE_ACCOUNT</code> – Evaluates only the account where you create the environment.</p> </li> </ul>"""
    organizational_unit_ids: NotRequired[
        "capo_assurance.types.organizational_unit_id_list.OrganizationalUnitIdList"
    ]
    """<p>The organizational units to scope the organization environment's evaluation to. Only valid when the environment scope is ORGANIZATION. When omitted, the entire organization is in scope. Must contain at least one OU when provided. Accounts in nested OUs under a listed OU are included.</p>"""
    tags: NotRequired["capo_assurance.types.tag_list.TagList"]
    """<p>The tags attached to the resource, as key-value pairs.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateEnvironmentInput) -> dict:
    out: dict = {}
    out["environmentName"] = value["environment_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "domain_prefix" in value:
        out["domainPrefix"] = value["domain_prefix"]
    if "operator_role" in value:
        out["operatorRole"] = value["operator_role"]
    if "identity_store" in value:
        import capo_assurance.types.identity_store_config

        out["identityStore"] = (
            capo_assurance.types.identity_store_config.serialize_cbor(
                value["identity_store"]
            )
        )
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "regions" in value:
        import capo_assurance.types.region_list

        out["regions"] = capo_assurance.types.region_list.serialize_cbor(
            value["regions"]
        )
    if "environment_scope" in value:
        import capo_assurance.types.environment_scope

        out["environmentScope"] = capo_assurance.types.environment_scope.serialize_cbor(
            value["environment_scope"]
        )
    if "organizational_unit_ids" in value:
        import capo_assurance.types.organizational_unit_id_list

        out["organizationalUnitIds"] = (
            capo_assurance.types.organizational_unit_id_list.serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    if "tags" in value:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateEnvironmentInput:
    out: CreateEnvironmentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("domainPrefix") is not None:
        out["domain_prefix"] = data["domainPrefix"]
    if data.get("operatorRole") is not None:
        out["operator_role"] = data["operatorRole"]
    if data.get("identityStore") is not None:
        import capo_assurance.types.identity_store_config

        out["identity_store"] = (
            capo_assurance.types.identity_store_config.deserialize_cbor(
                data["identityStore"]
            )
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("regions") is not None:
        import capo_assurance.types.region_list

        out["regions"] = capo_assurance.types.region_list.deserialize_cbor(
            data["regions"]
        )
    if data.get("environmentScope") is not None:
        import capo_assurance.types.environment_scope

        out["environment_scope"] = (
            capo_assurance.types.environment_scope.deserialize_cbor(
                data["environmentScope"]
            )
        )
    if data.get("organizationalUnitIds") is not None:
        import capo_assurance.types.organizational_unit_id_list

        out["organizational_unit_ids"] = (
            capo_assurance.types.organizational_unit_id_list.deserialize_cbor(
                data["organizationalUnitIds"]
            )
        )
    if data.get("tags") is not None:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.deserialize_cbor(data["tags"])
    return out
