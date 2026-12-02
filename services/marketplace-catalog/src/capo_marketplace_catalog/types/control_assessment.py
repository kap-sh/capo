"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ControlAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.control_assessment_result
    import capo_marketplace_catalog.types.control_error_list
    import capo_marketplace_catalog.types.control_summary
    import capo_marketplace_catalog.types.resource_id
    import capo_marketplace_catalog.types.verification_source


class ControlAssessment(TypedDict, closed=True):
    control_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>The unique ID of the control that was evaluated.</p>"""
    control_assessment_result: NotRequired[
        "capo_marketplace_catalog.types.control_assessment_result.ControlAssessmentResult"
    ]
    """<p>The result of the control evaluation.</p>"""
    verification_source: NotRequired[
        "capo_marketplace_catalog.types.verification_source.VerificationSource"
    ]
    """<p>Where the result of the control came from. This value doesn't say whether the control passed. A control that you attested to can still have a result of <code>PASS</code>. Valid values are:</p> <ul> <li> <p> <code>AWS_VERIFIED</code> - AWS evaluated the control.</p> </li> <li> <p> <code>SELF_ATTESTED</code> - You attested to the result of the control.</p> </li> </ul>"""
    errors: NotRequired[
        "capo_marketplace_catalog.types.control_error_list.ControlErrorList"
    ]
    """<p>An array of <code>ControlError</code> objects associated with the control evaluation.</p>"""
    control_summary: NotRequired[
        "capo_marketplace_catalog.types.control_summary.ControlSummary"
    ]
    """<p>A summary of what the control produced, such as recommendations for the listing.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ControlAssessment) -> dict:
    out: dict = {}
    if "control_id" in value:
        out["ControlId"] = value["control_id"]
    if "control_assessment_result" in value:
        import capo_marketplace_catalog.types.control_assessment_result

        out["ControlAssessmentResult"] = (
            capo_marketplace_catalog.types.control_assessment_result.serialize_json(
                value["control_assessment_result"]
            )
        )
    if "verification_source" in value:
        import capo_marketplace_catalog.types.verification_source

        out["VerificationSource"] = (
            capo_marketplace_catalog.types.verification_source.serialize_json(
                value["verification_source"]
            )
        )
    if "errors" in value:
        import capo_marketplace_catalog.types.control_error_list

        out["Errors"] = (
            capo_marketplace_catalog.types.control_error_list.serialize_json(
                value["errors"]
            )
        )
    if "control_summary" in value:
        import capo_marketplace_catalog.types.control_summary

        out["ControlSummary"] = (
            capo_marketplace_catalog.types.control_summary.serialize_json(
                value["control_summary"]
            )
        )
    return out


def deserialize_json(data: dict) -> ControlAssessment:
    out: ControlAssessment = {}  # type: ignore[typeddict-item]
    if data.get("ControlId") is not None:
        out["control_id"] = data["ControlId"]
    if data.get("ControlAssessmentResult") is not None:
        import capo_marketplace_catalog.types.control_assessment_result

        out["control_assessment_result"] = (
            capo_marketplace_catalog.types.control_assessment_result.deserialize_json(
                data["ControlAssessmentResult"]
            )
        )
    if data.get("VerificationSource") is not None:
        import capo_marketplace_catalog.types.verification_source

        out["verification_source"] = (
            capo_marketplace_catalog.types.verification_source.deserialize_json(
                data["VerificationSource"]
            )
        )
    if data.get("Errors") is not None:
        import capo_marketplace_catalog.types.control_error_list

        out["errors"] = (
            capo_marketplace_catalog.types.control_error_list.deserialize_json(
                data["Errors"]
            )
        )
    if data.get("ControlSummary") is not None:
        import capo_marketplace_catalog.types.control_summary

        out["control_summary"] = (
            capo_marketplace_catalog.types.control_summary.deserialize_json(
                data["ControlSummary"]
            )
        )
    return out
