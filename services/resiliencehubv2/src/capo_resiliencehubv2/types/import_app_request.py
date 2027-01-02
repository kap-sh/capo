"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ImportAppRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.associated_system_list
    import capo_resiliencehubv2.types.client_token
    import capo_resiliencehubv2.types.kms_key_id
    import capo_resiliencehubv2.types.tag_map


class ImportAppRequest(TypedDict, closed=True):
    v1_app_arn: "capo_resiliencehubv2.types.arn.Arn"
    policy_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    kms_key_id: NotRequired["capo_resiliencehubv2.types.kms_key_id.KmsKeyId"]
    skip_manually_added_resources: NotRequired["bool"]
    """<p>Whether to skip manually added resources during import.</p>"""
    associated_systems: NotRequired[
        "capo_resiliencehubv2.types.associated_system_list.AssociatedSystemList"
    ]
    """<p>The systems to associate with the imported service.</p>"""
    tags: NotRequired["capo_resiliencehubv2.types.tag_map.TagMap"]
    client_token: NotRequired["capo_resiliencehubv2.types.client_token.ClientToken"]


# --- restJson1 ser/de ---
def _serialize_json(value: ImportAppRequest) -> dict:
    out: dict = {}
    out["v1AppArn"] = value["v1_app_arn"]
    if "policy_arn" in value:
        out["policyArn"] = value["policy_arn"]
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "skip_manually_added_resources" in value:
        out["skipManuallyAddedResources"] = value["skip_manually_added_resources"]
    if "associated_systems" in value:
        import capo_resiliencehubv2.types.associated_system_list

        out["associatedSystems"] = (
            capo_resiliencehubv2.types.associated_system_list._serialize_json(
                value["associated_systems"]
            )
        )
    if "tags" in value:
        import capo_resiliencehubv2.types.tag_map

        out["tags"] = capo_resiliencehubv2.types.tag_map._serialize_json(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: ImportAppRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
