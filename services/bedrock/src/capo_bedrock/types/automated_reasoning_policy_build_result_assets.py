"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyBuildResultAssets``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_build_log
    import capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest
    import capo_bedrock.types.automated_reasoning_policy_definition
    import capo_bedrock.types.automated_reasoning_policy_definition_quality_report
    import capo_bedrock.types.automated_reasoning_policy_fidelity_report
    import capo_bedrock.types.automated_reasoning_policy_generated_test_cases
    import capo_bedrock.types.automated_reasoning_policy_scenarios
    import capo_bedrock.types.automated_reasoning_policy_source_document


class AutomatedReasoningPolicyBuildResultAssetsPolicyDefinitionMember(
    TypedDict, closed=True
):
    policyDefinition: "capo_bedrock.types.automated_reasoning_policy_definition.AutomatedReasoningPolicyDefinition"


class AutomatedReasoningPolicyBuildResultAssetsQualityReportMember(
    TypedDict, closed=True
):
    qualityReport: "capo_bedrock.types.automated_reasoning_policy_definition_quality_report.AutomatedReasoningPolicyDefinitionQualityReport"


class AutomatedReasoningPolicyBuildResultAssetsBuildLogMember(TypedDict, closed=True):
    buildLog: "capo_bedrock.types.automated_reasoning_policy_build_log.AutomatedReasoningPolicyBuildLog"


class AutomatedReasoningPolicyBuildResultAssetsGeneratedTestCasesMember(
    TypedDict, closed=True
):
    generatedTestCases: "capo_bedrock.types.automated_reasoning_policy_generated_test_cases.AutomatedReasoningPolicyGeneratedTestCases"


class AutomatedReasoningPolicyBuildResultAssetsPolicyScenariosMember(
    TypedDict, closed=True
):
    policyScenarios: "capo_bedrock.types.automated_reasoning_policy_scenarios.AutomatedReasoningPolicyScenarios"


class AutomatedReasoningPolicyBuildResultAssetsAssetManifestMember(
    TypedDict, closed=True
):
    assetManifest: "capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest.AutomatedReasoningPolicyBuildResultAssetManifest"


class AutomatedReasoningPolicyBuildResultAssetsDocumentMember(TypedDict, closed=True):
    document: "capo_bedrock.types.automated_reasoning_policy_source_document.AutomatedReasoningPolicySourceDocument"


class AutomatedReasoningPolicyBuildResultAssetsFidelityReportMember(
    TypedDict, closed=True
):
    fidelityReport: "capo_bedrock.types.automated_reasoning_policy_fidelity_report.AutomatedReasoningPolicyFidelityReport"


AutomatedReasoningPolicyBuildResultAssets: TypeAlias = (
    AutomatedReasoningPolicyBuildResultAssetsPolicyDefinitionMember
    | AutomatedReasoningPolicyBuildResultAssetsQualityReportMember
    | AutomatedReasoningPolicyBuildResultAssetsBuildLogMember
    | AutomatedReasoningPolicyBuildResultAssetsGeneratedTestCasesMember
    | AutomatedReasoningPolicyBuildResultAssetsPolicyScenariosMember
    | AutomatedReasoningPolicyBuildResultAssetsAssetManifestMember
    | AutomatedReasoningPolicyBuildResultAssetsDocumentMember
    | AutomatedReasoningPolicyBuildResultAssetsFidelityReportMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningPolicyBuildResultAssets:
    if data.get("policyDefinition") is not None:
        import capo_bedrock.types.automated_reasoning_policy_definition

        return {
            "policyDefinition": capo_bedrock.types.automated_reasoning_policy_definition._deserialize_json(
                data["policyDefinition"]
            )
        }
    elif data.get("qualityReport") is not None:
        import capo_bedrock.types.automated_reasoning_policy_definition_quality_report

        return {
            "qualityReport": capo_bedrock.types.automated_reasoning_policy_definition_quality_report._deserialize_json(
                data["qualityReport"]
            )
        }
    elif data.get("buildLog") is not None:
        import capo_bedrock.types.automated_reasoning_policy_build_log

        return {
            "buildLog": capo_bedrock.types.automated_reasoning_policy_build_log._deserialize_json(
                data["buildLog"]
            )
        }
    elif data.get("generatedTestCases") is not None:
        import capo_bedrock.types.automated_reasoning_policy_generated_test_cases

        return {
            "generatedTestCases": capo_bedrock.types.automated_reasoning_policy_generated_test_cases._deserialize_json(
                data["generatedTestCases"]
            )
        }
    elif data.get("policyScenarios") is not None:
        import capo_bedrock.types.automated_reasoning_policy_scenarios

        return {
            "policyScenarios": capo_bedrock.types.automated_reasoning_policy_scenarios._deserialize_json(
                data["policyScenarios"]
            )
        }
    elif data.get("assetManifest") is not None:
        import capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest

        return {
            "assetManifest": capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest._deserialize_json(
                data["assetManifest"]
            )
        }
    elif data.get("document") is not None:
        import capo_bedrock.types.automated_reasoning_policy_source_document

        return {
            "document": capo_bedrock.types.automated_reasoning_policy_source_document._deserialize_json(
                data["document"]
            )
        }
    elif data.get("fidelityReport") is not None:
        import capo_bedrock.types.automated_reasoning_policy_fidelity_report

        return {
            "fidelityReport": capo_bedrock.types.automated_reasoning_policy_fidelity_report._deserialize_json(
                data["fidelityReport"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AutomatedReasoningPolicyBuildResultAssets: no recognized variant key"
        )


def _redact_sensitive(
    value: AutomatedReasoningPolicyBuildResultAssets,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policyDefinition" in value:
        import capo_bedrock.types.automated_reasoning_policy_definition

        out["policyDefinition"] = (
            capo_bedrock.types.automated_reasoning_policy_definition._redact_sensitive(
                value["policyDefinition"]
            )
        )
    if "qualityReport" in value:
        import capo_bedrock.types.automated_reasoning_policy_definition_quality_report

        out["qualityReport"] = (
            capo_bedrock.types.automated_reasoning_policy_definition_quality_report._redact_sensitive(
                value["qualityReport"]
            )
        )
    if "buildLog" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_log

        out["buildLog"] = (
            capo_bedrock.types.automated_reasoning_policy_build_log._redact_sensitive(
                value["buildLog"]
            )
        )
    if "generatedTestCases" in value:
        import capo_bedrock.types.automated_reasoning_policy_generated_test_cases

        out["generatedTestCases"] = (
            capo_bedrock.types.automated_reasoning_policy_generated_test_cases._redact_sensitive(
                value["generatedTestCases"]
            )
        )
    if "policyScenarios" in value:
        import capo_bedrock.types.automated_reasoning_policy_scenarios

        out["policyScenarios"] = (
            capo_bedrock.types.automated_reasoning_policy_scenarios._redact_sensitive(
                value["policyScenarios"]
            )
        )
    if "assetManifest" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest

        out["assetManifest"] = (
            capo_bedrock.types.automated_reasoning_policy_build_result_asset_manifest._redact_sensitive(
                value["assetManifest"]
            )
        )
    if "document" in value:
        import capo_bedrock.types.automated_reasoning_policy_source_document

        out["document"] = (
            capo_bedrock.types.automated_reasoning_policy_source_document._redact_sensitive(
                value["document"]
            )
        )
    if "fidelityReport" in value:
        import capo_bedrock.types.automated_reasoning_policy_fidelity_report

        out["fidelityReport"] = (
            capo_bedrock.types.automated_reasoning_policy_fidelity_report._redact_sensitive(
                value["fidelityReport"]
            )
        )
    return out
