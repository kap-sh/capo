"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClarifyCheckStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.string1024


class ClarifyCheckStepMetadata(TypedDict, closed=True):
    check_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The type of the Clarify Check step</p>"""
    baseline_used_for_drift_check_constraints: NotRequired[
        "capo_sagemaker.types.string1024.String1024"
    ]
    """<p>The Amazon S3 URI of baseline constraints file to be used for the drift check.</p>"""
    calculated_baseline_constraints: NotRequired[
        "capo_sagemaker.types.string1024.String1024"
    ]
    """<p>The Amazon S3 URI of the newly calculated baseline constraints file.</p>"""
    model_package_group_name: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The model package group name.</p>"""
    violation_report: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p>The Amazon S3 URI of the violation report if violations are detected.</p>"""
    check_job_arn: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The Amazon Resource Name (ARN) of the check processing job that was run by this step's execution.</p>"""
    skip_check: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>This flag indicates if the drift check against the previous baseline will be skipped or not. If it is set to <code>False</code>, the previous baseline of the configured check type must be available.</p>"""
    register_new_baseline: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>This flag indicates if a newly calculated baseline can be accessed through step properties <code>BaselineUsedForDriftCheckConstraints</code> and <code>BaselineUsedForDriftCheckStatistics</code>. If it is set to <code>False</code>, the previous baseline of the configured check type must also be available. These can be accessed through the <code>BaselineUsedForDriftCheckConstraints</code> property. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClarifyCheckStepMetadata:
    out: ClarifyCheckStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("CheckType") is not None:
        out["check_type"] = data["CheckType"]
    if data.get("BaselineUsedForDriftCheckConstraints") is not None:
        out["baseline_used_for_drift_check_constraints"] = data[
            "BaselineUsedForDriftCheckConstraints"
        ]
    if data.get("CalculatedBaselineConstraints") is not None:
        out["calculated_baseline_constraints"] = data["CalculatedBaselineConstraints"]
    if data.get("ModelPackageGroupName") is not None:
        out["model_package_group_name"] = data["ModelPackageGroupName"]
    if data.get("ViolationReport") is not None:
        out["violation_report"] = data["ViolationReport"]
    if data.get("CheckJobArn") is not None:
        out["check_job_arn"] = data["CheckJobArn"]
    if data.get("SkipCheck") is not None:
        out["skip_check"] = data["SkipCheck"]
    if data.get("RegisterNewBaseline") is not None:
        out["register_new_baseline"] = data["RegisterNewBaseline"]
    return out
