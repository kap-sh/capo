"""Generated from Smithy shape ``com.amazonaws.macie2#GetAutomatedDiscoveryConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.auto_enable_mode
    import capo_macie2.types.automated_discovery_status
    import capo_macie2.types.classification_scope_id
    import capo_macie2.types.sensitivity_inspection_template_id
    import capo_macie2.types.timestamp


class GetAutomatedDiscoveryConfigurationResponse(TypedDict, closed=True):
    auto_enable_organization_members: NotRequired[
        "capo_macie2.types.auto_enable_mode.AutoEnableMode"
    ]
    """<p>Specifies whether automated sensitive data discovery is enabled automatically for accounts in the organization. Possible values are: ALL, enable it for all existing accounts and new member accounts; NEW, enable it only for new member accounts; and, NONE, don't enable it for any accounts.</p>"""
    classification_scope_id: NotRequired[
        "capo_macie2.types.classification_scope_id.ClassificationScopeId"
    ]
    """<p>The unique identifier for the classification scope that's used when performing automated sensitive data discovery. The classification scope specifies S3 buckets to exclude from analyses.</p>"""
    disabled_at: NotRequired["capo_macie2.types.timestamp.Timestamp"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was most recently disabled. This value is null if automated sensitive data discovery is currently enabled.</p>"""
    first_enabled_at: NotRequired["capo_macie2.types.timestamp.Timestamp"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was initially enabled. This value is null if automated sensitive data discovery has never been enabled.</p>"""
    last_updated_at: NotRequired["capo_macie2.types.timestamp.Timestamp"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the configuration settings or status of automated sensitive data discovery was most recently changed.</p>"""
    sensitivity_inspection_template_id: NotRequired[
        "capo_macie2.types.sensitivity_inspection_template_id.SensitivityInspectionTemplateId"
    ]
    """<p>The unique identifier for the sensitivity inspection template that's used when performing automated sensitive data discovery. The template specifies which allow lists, custom data identifiers, and managed data identifiers to use when analyzing data.</p>"""
    status: NotRequired[
        "capo_macie2.types.automated_discovery_status.AutomatedDiscoveryStatus"
    ]
    """<p>The current status of automated sensitive data discovery for the organization or account. Possible values are: ENABLED, use the specified settings to perform automated sensitive data discovery activities; and, DISABLED, don't perform automated sensitive data discovery activities.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAutomatedDiscoveryConfigurationResponse:
    out: GetAutomatedDiscoveryConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoEnableOrganizationMembers") is not None:
        import capo_macie2.types.auto_enable_mode

        out["auto_enable_organization_members"] = (
            capo_macie2.types.auto_enable_mode._deserialize_json(
                data["autoEnableOrganizationMembers"]
            )
        )
    if data.get("classificationScopeId") is not None:
        out["classification_scope_id"] = data["classificationScopeId"]
    if data.get("disabledAt") is not None:
        import capo_macie2.types.timestamp

        out["disabled_at"] = capo_macie2.types.timestamp._deserialize_json(
            data["disabledAt"]
        )
    if data.get("firstEnabledAt") is not None:
        import capo_macie2.types.timestamp

        out["first_enabled_at"] = capo_macie2.types.timestamp._deserialize_json(
            data["firstEnabledAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_macie2.types.timestamp

        out["last_updated_at"] = capo_macie2.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("sensitivityInspectionTemplateId") is not None:
        out["sensitivity_inspection_template_id"] = data[
            "sensitivityInspectionTemplateId"
        ]
    if data.get("status") is not None:
        import capo_macie2.types.automated_discovery_status

        out["status"] = capo_macie2.types.automated_discovery_status._deserialize_json(
            data["status"]
        )
    return out
