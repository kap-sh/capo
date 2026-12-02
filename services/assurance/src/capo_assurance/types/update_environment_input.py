"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.environment_description
    import capo_assurance.types.environment_scope
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_store_update
    import capo_assurance.types.optional_kms_key_arn
    import capo_assurance.types.organizational_unit_ids_update
    import capo_assurance.types.region_list


class UpdateEnvironmentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    description: NotRequired[
        "capo_assurance.types.environment_description.EnvironmentDescription"
    ]
    """<p>A description of the environment.</p>"""
    identity_store: NotRequired[
        "capo_assurance.types.identity_store_update.IdentityStoreUpdate"
    ]
    """<p>The update to the identity store configuration. You can provide a new configuration or disable the identity store.</p>"""
    operator_role: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The IAM role that AWS Assurance assumes to issue temporary credentials to operators who use your application. The role's trust policy must allow the AWS Assurance service principal to call <code>sts:AssumeRole</code>.</p>"""
    kms_key_arn: NotRequired[
        "capo_assurance.types.optional_kms_key_arn.OptionalKmsKeyArn"
    ]
    """<p>The ARN of the AWS KMS key that encrypts evidence. To change the key, specify a new ARN. To remove the key, specify an empty string.</p>"""
    regions: NotRequired["capo_assurance.types.region_list.RegionList"]
    """<p>The AWS Regions to evaluate across. Replaces existing list. Send empty list to revert to all generally available Regions in the partition.</p>"""
    environment_scope: NotRequired[
        "capo_assurance.types.environment_scope.EnvironmentScope"
    ]
    """<p>The set of AWS accounts this environment evaluates.</p> <p>ORGANIZATION: convert the environment into an organization environment. Only valid when the environment is owned by the organization's management account and AWS Organizations trusted access for AWS Assurance is enabled; you must be in that organization. Idempotent when the scope is already ORGANIZATION.</p> <p>SINGLE_ACCOUNT: revert the environment to evaluating only its own account. This operation is idempotent when the scope is already SINGLE_ACCOUNT. After this change, the environment no longer evaluates organization member accounts.</p> <p>null or omitted: leaves the environment's scope unchanged.</p>"""
    organizational_unit_ids: NotRequired[
        "capo_assurance.types.organizational_unit_ids_update.OrganizationalUnitIdsUpdate"
    ]
    """<p>The replacement organizational unit scope for the environment. Provide a replacement list of organizational units, or set cleared to evaluate the entire organization. Only valid on an organization environment, or together with a scope change to ORGANIZATION. Null or omitted leaves organizational unit scoping unchanged.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateEnvironmentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "identity_store" in value:
        import capo_assurance.types.identity_store_update

        out["identityStore"] = (
            capo_assurance.types.identity_store_update.serialize_cbor(
                value["identity_store"]
            )
        )
    if "operator_role" in value:
        out["operatorRole"] = value["operator_role"]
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
        import capo_assurance.types.organizational_unit_ids_update

        out["organizationalUnitIds"] = (
            capo_assurance.types.organizational_unit_ids_update.serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> UpdateEnvironmentInput:
    out: UpdateEnvironmentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("identityStore") is not None:
        import capo_assurance.types.identity_store_update

        out["identity_store"] = (
            capo_assurance.types.identity_store_update.deserialize_cbor(
                data["identityStore"]
            )
        )
    if data.get("operatorRole") is not None:
        out["operator_role"] = data["operatorRole"]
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
        import capo_assurance.types.organizational_unit_ids_update

        out["organizational_unit_ids"] = (
            capo_assurance.types.organizational_unit_ids_update.deserialize_cbor(
                data["organizationalUnitIds"]
            )
        )
    return out
