"""Generated from Smithy shape ``com.amazonaws.assurance#Environment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.domain_prefix
    import capo_assurance.types.environment_description
    import capo_assurance.types.environment_id
    import capo_assurance.types.environment_name
    import capo_assurance.types.environment_scope
    import capo_assurance.types.environment_status
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_store_info
    import capo_assurance.types.kms_key_arn
    import capo_assurance.types.organizational_unit_id_list
    import capo_assurance.types.region_list
    import capo_assurance.types.resource_arn
    import capo_assurance.types.s3_uri
    import capo_assurance.types.tag_list


class Environment(TypedDict, closed=True):
    environment_id: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The unique identifier of the environment.</p>"""
    environment_name: NotRequired[
        "capo_assurance.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the environment.</p>"""
    environment_arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The ARN of this governance environment.</p>"""
    description: NotRequired[
        "capo_assurance.types.environment_description.EnvironmentDescription"
    ]
    """<p>A description of the environment.</p>"""
    identity_store: NotRequired[
        "capo_assurance.types.identity_store_info.IdentityStoreInfo"
    ]
    """<p>The identity store configuration.</p>"""
    domain_prefix: NotRequired["capo_assurance.types.domain_prefix.DomainPrefix"]
    """<p>The optional custom domain prefix for the environment portal URL. The prefix must be unique within the AWS Region. If you don't specify a prefix, AWS Assurance uses the environment ID. You can't change the prefix after you create the environment.</p>"""
    service_role: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The IAM role AWS Assurance assumes to discover and evaluate the account's resources. Not set for ORGANIZATION environments, which always use the AWS Assurance service-linked role (AWSServiceRoleForAssurance) in each member account.</p>"""
    operator_role: NotRequired["capo_assurance.types.iam_role_arn.IamRoleArn"]
    """<p>The IAM role assumed to issue temporary credentials for operator application users (both IAM and IAM Identity Center flows). Trust policy must allow the AWS Assurance service principal to sts:AssumeRole.</p>"""
    kms_key_arn: NotRequired["capo_assurance.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of a customer managed AWS KMS key used to encrypt evidence at rest. When set, the service encrypts new evidence uploads using this key.</p>"""
    status: "capo_assurance.types.environment_status.EnvironmentStatus"
    """<p>The current lifecycle state of the environment.</p>"""
    regions: NotRequired["capo_assurance.types.region_list.RegionList"]
    """<p>The AWS Regions in scope for evaluation. When empty or omitted, the environment evaluates all generally available Regions in the partition. Applies to all accounts.</p>"""
    environment_scope: NotRequired[
        "capo_assurance.types.environment_scope.EnvironmentScope"
    ]
    """<p>The set of AWS accounts this environment evaluates (read-only).</p>"""
    organizational_unit_ids: NotRequired[
        "capo_assurance.types.organizational_unit_id_list.OrganizationalUnitIdList"
    ]
    """<p>The organizational units this environment's evaluation is scoped to. Only present on organization environments. When absent, the entire organization is in scope. Accounts in nested OUs under a listed OU are included.</p>"""
    evidence_location: NotRequired["capo_assurance.types.s3_uri.S3Uri"]
    """<p>The evidence bucket location. Read-only. To configure evidence sources, use <code>CreateEnvironmentConnection</code>.</p>"""
    tags: NotRequired["capo_assurance.types.tag_list.TagList"]
    """<p>The tags attached to the resource, as key-value pairs.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the environment was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the environment was last updated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Environment) -> dict:
    out: dict = {}
    out["environmentId"] = value["environment_id"]
    if "environment_name" in value:
        out["environmentName"] = value["environment_name"]
    out["environmentArn"] = value["environment_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "identity_store" in value:
        import capo_assurance.types.identity_store_info

        out["identityStore"] = capo_assurance.types.identity_store_info.serialize_cbor(
            value["identity_store"]
        )
    if "domain_prefix" in value:
        out["domainPrefix"] = value["domain_prefix"]
    if "service_role" in value:
        out["serviceRole"] = value["service_role"]
    if "operator_role" in value:
        out["operatorRole"] = value["operator_role"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_assurance.types.environment_status

    out["status"] = capo_assurance.types.environment_status.serialize_cbor(
        value["status"]
    )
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
    if "evidence_location" in value:
        out["evidenceLocation"] = value["evidence_location"]
    if "tags" in value:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.serialize_cbor(value["tags"])
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> Environment:
    out: Environment = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("identityStore") is not None:
        import capo_assurance.types.identity_store_info

        out["identity_store"] = (
            capo_assurance.types.identity_store_info.deserialize_cbor(
                data["identityStore"]
            )
        )
    if data.get("domainPrefix") is not None:
        out["domain_prefix"] = data["domainPrefix"]
    if data.get("serviceRole") is not None:
        out["service_role"] = data["serviceRole"]
    if data.get("operatorRole") is not None:
        out["operator_role"] = data["operatorRole"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("status") is not None:
        import capo_assurance.types.environment_status

        out["status"] = capo_assurance.types.environment_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.environment_status.EnvironmentStatus", ""
        )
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
    if data.get("evidenceLocation") is not None:
        out["evidence_location"] = data["evidenceLocation"]
    if data.get("tags") is not None:
        import capo_assurance.types.tag_list

        out["tags"] = capo_assurance.types.tag_list.deserialize_cbor(data["tags"])
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out
