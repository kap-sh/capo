"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationEvidenceBody``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.attack_flow_ids
    import capo_continuum.types.exploitability_verdict
    import capo_continuum.types.flow_verdicts
    import capo_continuum.types.per_finding_results
    import capo_continuum.types.validation_executed_proof
    import capo_continuum.types.validation_exploit_artifact
    import capo_continuum.types.validation_source_analysis
    import capo_continuum.types.validation_terminal_status


class ValidationEvidenceBody(TypedDict, closed=True):
    exploitable: "capo_continuum.types.exploitability_verdict.ExploitabilityVerdict"
    """<p>The exploitable.</p>"""
    terminal_status: NotRequired[
        "capo_continuum.types.validation_terminal_status.ValidationTerminalStatus"
    ]
    """<p>The terminal Status.</p>"""
    flow_verdicts: NotRequired["capo_continuum.types.flow_verdicts.FlowVerdicts"]
    """<p>The flow Verdicts.</p>"""
    attack_flows_confirmed: NotRequired[
        "capo_continuum.types.attack_flow_ids.AttackFlowIds"
    ]
    """<p>The attack Flows Confirmed.</p>"""
    exploit_artifact: NotRequired[
        "capo_continuum.types.validation_exploit_artifact.ValidationExploitArtifact"
    ]
    """<p>A concrete exploit payload and the effect validation observed from it.</p>"""
    executed_proof: NotRequired[
        "capo_continuum.types.validation_executed_proof.ValidationExecutedProof"
    ]
    """<p>Proof of exploitability the validation agent produced by executing code against the repository under test, with the output that execution produced.</p>"""
    source_analysis: NotRequired[
        "capo_continuum.types.validation_source_analysis.ValidationSourceAnalysis"
    ]
    """<p>Proof of exploitability the validation agent produced by reading the repository's source, with nothing built or run. Further members, such as diagram and references, can be added later as optional details.</p>"""
    per_finding_results: NotRequired[
        "capo_continuum.types.per_finding_results.PerFindingResults"
    ]
    """<p>The per Finding Results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationEvidenceBody:
    out: ValidationEvidenceBody = {}  # type: ignore[typeddict-item]
    if data.get("exploitable") is not None:
        import capo_continuum.types.exploitability_verdict

        out["exploitable"] = (
            capo_continuum.types.exploitability_verdict._deserialize_json(
                data["exploitable"]
            )
        )
    else:
        import typing

        out["exploitable"] = typing.cast(
            "capo_continuum.types.exploitability_verdict.ExploitabilityVerdict", ""
        )
    if data.get("terminalStatus") is not None:
        import capo_continuum.types.validation_terminal_status

        out["terminal_status"] = (
            capo_continuum.types.validation_terminal_status._deserialize_json(
                data["terminalStatus"]
            )
        )
    if data.get("flowVerdicts") is not None:
        import capo_continuum.types.flow_verdicts

        out["flow_verdicts"] = capo_continuum.types.flow_verdicts._deserialize_json(
            data["flowVerdicts"]
        )
    if data.get("attackFlowsConfirmed") is not None:
        import capo_continuum.types.attack_flow_ids

        out["attack_flows_confirmed"] = (
            capo_continuum.types.attack_flow_ids._deserialize_json(
                data["attackFlowsConfirmed"]
            )
        )
    if data.get("exploitArtifact") is not None:
        import capo_continuum.types.validation_exploit_artifact

        out["exploit_artifact"] = (
            capo_continuum.types.validation_exploit_artifact._deserialize_json(
                data["exploitArtifact"]
            )
        )
    if data.get("executedProof") is not None:
        import capo_continuum.types.validation_executed_proof

        out["executed_proof"] = (
            capo_continuum.types.validation_executed_proof._deserialize_json(
                data["executedProof"]
            )
        )
    if data.get("sourceAnalysis") is not None:
        import capo_continuum.types.validation_source_analysis

        out["source_analysis"] = (
            capo_continuum.types.validation_source_analysis._deserialize_json(
                data["sourceAnalysis"]
            )
        )
    if data.get("perFindingResults") is not None:
        import capo_continuum.types.per_finding_results

        out["per_finding_results"] = (
            capo_continuum.types.per_finding_results._deserialize_json(
                data["perFindingResults"]
            )
        )
    return out
