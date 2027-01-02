"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#ComplianceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups_tagging_api.types.compliance_status
    import capo_resource_groups_tagging_api.types.tag_key_list


class ComplianceDetails(TypedDict, closed=True):
    noncompliant_keys: NotRequired[
        "capo_resource_groups_tagging_api.types.tag_key_list.TagKeyList"
    ]
    """<p>These tag keys on the resource are noncompliant with the effective tag policy.</p>"""
    keys_with_noncompliant_values: NotRequired[
        "capo_resource_groups_tagging_api.types.tag_key_list.TagKeyList"
    ]
    """<p>These are keys defined in the effective policy that are on the resource with either incorrect case treatment or noncompliant values. </p>"""
    missing_tag_keys: NotRequired[
        "capo_resource_groups_tagging_api.types.tag_key_list.TagKeyList"
    ]
    """<p>These tag keys are defined as required in the <code>report_required_tag_for</code> block of the effective tag policy, but are missing from the resource.</p>"""
    compliance_status: NotRequired[
        "capo_resource_groups_tagging_api.types.compliance_status.ComplianceStatus"
    ]
    """<p>Whether a resource is compliant with the effective tag policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComplianceDetails:
    out: ComplianceDetails = {}  # type: ignore[typeddict-item]
    if data.get("NoncompliantKeys") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["noncompliant_keys"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_aws_json_1_1(
                data["NoncompliantKeys"]
            )
        )
    if data.get("KeysWithNoncompliantValues") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["keys_with_noncompliant_values"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_aws_json_1_1(
                data["KeysWithNoncompliantValues"]
            )
        )
    if data.get("MissingTagKeys") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["missing_tag_keys"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_aws_json_1_1(
                data["MissingTagKeys"]
            )
        )
    if data.get("ComplianceStatus") is not None:
        out["compliance_status"] = data["ComplianceStatus"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ComplianceDetails:
    out: ComplianceDetails = {}  # type: ignore[typeddict-item]
    if data.get("NoncompliantKeys") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["noncompliant_keys"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_cbor(
                data["NoncompliantKeys"]
            )
        )
    if data.get("KeysWithNoncompliantValues") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["keys_with_noncompliant_values"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_cbor(
                data["KeysWithNoncompliantValues"]
            )
        )
    if data.get("MissingTagKeys") is not None:
        import capo_resource_groups_tagging_api.types.tag_key_list

        out["missing_tag_keys"] = (
            capo_resource_groups_tagging_api.types.tag_key_list._deserialize_cbor(
                data["MissingTagKeys"]
            )
        )
    if data.get("ComplianceStatus") is not None:
        out["compliance_status"] = data["ComplianceStatus"]
    return out
