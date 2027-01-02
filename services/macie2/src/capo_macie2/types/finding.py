"""Generated from Smithy shape ``com.amazonaws.macie2#Finding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__long
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.classification_details
    import capo_macie2.types.finding_category
    import capo_macie2.types.finding_type
    import capo_macie2.types.policy_details
    import capo_macie2.types.resources_affected
    import capo_macie2.types.severity


class Finding(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that the finding applies to. This is typically the account that owns the affected resource.</p>"""
    archived: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the finding is archived (suppressed).</p>"""
    category: NotRequired["capo_macie2.types.finding_category.FindingCategory"]
    """<p>The category of the finding. Possible values are: CLASSIFICATION, for a sensitive data finding; and, POLICY, for a policy finding.</p>"""
    classification_details: NotRequired[
        "capo_macie2.types.classification_details.ClassificationDetails"
    ]
    """<p>The details of a sensitive data finding. This value is null for a policy finding.</p>"""
    count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of the finding. For sensitive data findings, this value is always 1. All sensitive data findings are considered unique.</p>"""
    created_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie created the finding.</p>"""
    description: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The description of the finding.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the finding. This is a random string that Amazon Macie generates and assigns to a finding when it creates the finding.</p>"""
    partition: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services partition that Amazon Macie created the finding in.</p>"""
    policy_details: NotRequired["capo_macie2.types.policy_details.PolicyDetails"]
    """<p>The details of a policy finding. This value is null for a sensitive data finding.</p>"""
    region: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services Region that Amazon Macie created the finding in.</p>"""
    resources_affected: NotRequired[
        "capo_macie2.types.resources_affected.ResourcesAffected"
    ]
    """<p>The resources that the finding applies to.</p>"""
    sample: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the finding is a sample finding. A <i>sample finding</i> is a finding that uses example data to demonstrate what a finding might contain.</p>"""
    schema_version: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The version of the schema that was used to define the data structures in the finding.</p>"""
    severity: NotRequired["capo_macie2.types.severity.Severity"]
    """<p>The severity level and score for the finding.</p>"""
    title: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The brief description of the finding.</p>"""
    type: NotRequired["capo_macie2.types.finding_type.FindingType"]
    """<p>The type of the finding.</p>"""
    updated_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie last updated the finding. For sensitive data findings, this value is the same as the value for the createdAt property. All sensitive data findings are considered new.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Finding:
    out: Finding = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("archived") is not None:
        out["archived"] = data["archived"]
    if data.get("category") is not None:
        import capo_macie2.types.finding_category

        out["category"] = capo_macie2.types.finding_category._deserialize_json(
            data["category"]
        )
    if data.get("classificationDetails") is not None:
        import capo_macie2.types.classification_details

        out["classification_details"] = (
            capo_macie2.types.classification_details._deserialize_json(
                data["classificationDetails"]
            )
        )
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("createdAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["created_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("partition") is not None:
        out["partition"] = data["partition"]
    if data.get("policyDetails") is not None:
        import capo_macie2.types.policy_details

        out["policy_details"] = capo_macie2.types.policy_details._deserialize_json(
            data["policyDetails"]
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("resourcesAffected") is not None:
        import capo_macie2.types.resources_affected

        out["resources_affected"] = (
            capo_macie2.types.resources_affected._deserialize_json(
                data["resourcesAffected"]
            )
        )
    if data.get("sample") is not None:
        out["sample"] = data["sample"]
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    if data.get("severity") is not None:
        import capo_macie2.types.severity

        out["severity"] = capo_macie2.types.severity._deserialize_json(data["severity"])
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("type") is not None:
        import capo_macie2.types.finding_type

        out["type"] = capo_macie2.types.finding_type._deserialize_json(data["type"])
    if data.get("updatedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["updated_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["updatedAt"]
        )
    return out
