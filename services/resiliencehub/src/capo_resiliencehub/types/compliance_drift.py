"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ComplianceDrift``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.assessment_compliance
    import capo_resiliencehub.types.difference_type
    import capo_resiliencehub.types.drift_type
    import capo_resiliencehub.types.string255


class ComplianceDrift(TypedDict, closed=True):
    entity_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Identifier of an entity in which drift was detected. For compliance drift, the entity ID can be either application ID or the AppComponent ID.</p>"""
    entity_type: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>The type of entity in which drift was detected. For compliance drifts, Resilience Hub supports <code>AWS::ResilienceHub::AppComponent</code> and <code>AWS::ResilienceHub::Application</code>.</p>"""
    drift_type: NotRequired["capo_resiliencehub.types.drift_type.DriftType"]
    """<p>The type of drift detected. Currently, Resilience Hub supports only <b>ApplicationCompliance</b> drift type.</p>"""
    app_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Identifier of your application.</p>"""
    app_version: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Published version of your application on which drift was detected.</p>"""
    expected_reference_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Assessment identifier of a previous assessment of the same application version. Resilience Hub uses the previous assessment (associated with the reference identifier) to compare the compliance with the current assessment to identify drifts.</p>"""
    expected_value: NotRequired[
        "capo_resiliencehub.types.assessment_compliance.AssessmentCompliance"
    ]
    """<p>The expected compliance value of an entity.</p>"""
    actual_reference_id: NotRequired["capo_resiliencehub.types.string255.String255"]
    """<p>Assessment identifier that is associated with this drift item.</p>"""
    actual_value: NotRequired[
        "capo_resiliencehub.types.assessment_compliance.AssessmentCompliance"
    ]
    """<p>Actual compliance value of the entity.</p>"""
    diff_type: NotRequired["capo_resiliencehub.types.difference_type.DifferenceType"]
    """<p>Difference type between actual and expected recovery point objective (RPO) and recovery time objective (RTO) values. Currently, Resilience Hub supports only <code>NotEqual</code> difference type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComplianceDrift:
    out: ComplianceDrift = {}  # type: ignore[typeddict-item]
    if data.get("entityId") is not None:
        out["entity_id"] = data["entityId"]
    if data.get("entityType") is not None:
        out["entity_type"] = data["entityType"]
    if data.get("driftType") is not None:
        import capo_resiliencehub.types.drift_type

        out["drift_type"] = capo_resiliencehub.types.drift_type._deserialize_json(
            data["driftType"]
        )
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("appVersion") is not None:
        out["app_version"] = data["appVersion"]
    if data.get("expectedReferenceId") is not None:
        out["expected_reference_id"] = data["expectedReferenceId"]
    if data.get("expectedValue") is not None:
        import capo_resiliencehub.types.assessment_compliance

        out["expected_value"] = (
            capo_resiliencehub.types.assessment_compliance._deserialize_json(
                data["expectedValue"]
            )
        )
    if data.get("actualReferenceId") is not None:
        out["actual_reference_id"] = data["actualReferenceId"]
    if data.get("actualValue") is not None:
        import capo_resiliencehub.types.assessment_compliance

        out["actual_value"] = (
            capo_resiliencehub.types.assessment_compliance._deserialize_json(
                data["actualValue"]
            )
        )
    if data.get("diffType") is not None:
        import capo_resiliencehub.types.difference_type

        out["diff_type"] = capo_resiliencehub.types.difference_type._deserialize_json(
            data["diffType"]
        )
    return out
