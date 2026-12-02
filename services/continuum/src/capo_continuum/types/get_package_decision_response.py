"""Generated from Smithy shape ``com.amazonaws.continuum#GetPackageDecisionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.decision_id
    import capo_continuum.types.decision_reason
    import capo_continuum.types.enforcement_mode
    import capo_continuum.types.package_action
    import capo_continuum.types.package_url


class GetPackageDecisionResponse(TypedDict, closed=True):
    decision_id: "capo_continuum.types.decision_id.DecisionId"
    """<p>The ID of the decision.</p>"""
    evaluated_at: "datetime.datetime"
    """<p>The time the package was evaluated. Policy exceptions are applied based on this time.</p>"""
    completed_at: "datetime.datetime"
    """<p>The time the decision was recorded.</p>"""
    canonical_purl: "capo_continuum.types.package_url.PackageUrl"
    """<p>The package URL (purl) that was evaluated, as accepted by the service.</p>"""
    evaluated_action: "capo_continuum.types.package_action.PackageAction"
    """<p>The result of policy evaluation: DENY when the malicious-package baseline or a deny rule matched and no policy exception suppressed it, otherwise ALLOW.</p>"""
    enforcement_action: "capo_continuum.types.package_action.PackageAction"
    """<p>The action the caller was told to take. It differs from evaluatedAction only when enforcementMode is AUDIT.</p>"""
    enforcement_mode: "capo_continuum.types.enforcement_mode.EnforcementMode"
    """<p>The strongest enforcement mode among matches that a policy exception didn't suppress: ENFORCE for the malicious-package baseline or an enforced rule, AUDIT for an audit-mode rule. NONE when there is no such match, including when policy exceptions suppressed every match.</p>"""
    reason: "capo_continuum.types.decision_reason.DecisionReason"
    """<p>Why the decision was made.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPackageDecisionResponse) -> dict:
    out: dict = {}
    out["decisionId"] = value["decision_id"]
    import capo_continuum._protocol.serialize

    out["evaluatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["evaluated_at"]
    )
    import capo_continuum._protocol.serialize

    out["completedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["completed_at"]
    )
    out["canonicalPurl"] = value["canonical_purl"]
    import capo_continuum.types.package_action

    out["evaluatedAction"] = capo_continuum.types.package_action.serialize_json(
        value["evaluated_action"]
    )
    import capo_continuum.types.package_action

    out["enforcementAction"] = capo_continuum.types.package_action.serialize_json(
        value["enforcement_action"]
    )
    import capo_continuum.types.enforcement_mode

    out["enforcementMode"] = capo_continuum.types.enforcement_mode.serialize_json(
        value["enforcement_mode"]
    )
    import capo_continuum.types.decision_reason

    out["reason"] = capo_continuum.types.decision_reason.serialize_json(value["reason"])
    return out


def deserialize_json(data: dict) -> GetPackageDecisionResponse:
    out: GetPackageDecisionResponse = {}  # type: ignore[typeddict-item]
    if data.get("decisionId") is not None:
        out["decision_id"] = data["decisionId"]
    else:
        out["decision_id"] = ""
    if data.get("evaluatedAt") is not None:
        import datetime

        out["evaluated_at"] = datetime.datetime.fromisoformat(
            data["evaluatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["evaluated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("completedAt") is not None:
        import datetime

        out["completed_at"] = datetime.datetime.fromisoformat(
            data["completedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["completed_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("canonicalPurl") is not None:
        out["canonical_purl"] = data["canonicalPurl"]
    else:
        out["canonical_purl"] = ""
    if data.get("evaluatedAction") is not None:
        import capo_continuum.types.package_action

        out["evaluated_action"] = capo_continuum.types.package_action.deserialize_json(
            data["evaluatedAction"]
        )
    else:
        import typing

        out["evaluated_action"] = typing.cast(
            "capo_continuum.types.package_action.PackageAction", ""
        )
    if data.get("enforcementAction") is not None:
        import capo_continuum.types.package_action

        out["enforcement_action"] = (
            capo_continuum.types.package_action.deserialize_json(
                data["enforcementAction"]
            )
        )
    else:
        import typing

        out["enforcement_action"] = typing.cast(
            "capo_continuum.types.package_action.PackageAction", ""
        )
    if data.get("enforcementMode") is not None:
        import capo_continuum.types.enforcement_mode

        out["enforcement_mode"] = (
            capo_continuum.types.enforcement_mode.deserialize_json(
                data["enforcementMode"]
            )
        )
    else:
        import typing

        out["enforcement_mode"] = typing.cast(
            "capo_continuum.types.enforcement_mode.EnforcementMode", ""
        )
    if data.get("reason") is not None:
        import capo_continuum.types.decision_reason

        out["reason"] = capo_continuum.types.decision_reason.deserialize_json(
            data["reason"]
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_continuum.types.decision_reason.DecisionReason", ""
        )
    return out
