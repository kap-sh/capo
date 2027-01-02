"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#CodeReviewType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.analysis_types
    import capo_codeguru_reviewer.types.repository_analysis


class CodeReviewType(TypedDict, closed=True):
    repository_analysis: (
        "capo_codeguru_reviewer.types.repository_analysis.RepositoryAnalysis"
    )
    """<p>A code review that analyzes all code under a specified branch in an associated repository. The associated repository is specified using its ARN in <a href="https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CreateCodeReview">CreateCodeReview</a>.</p>"""
    analysis_types: NotRequired[
        "capo_codeguru_reviewer.types.analysis_types.AnalysisTypes"
    ]
    """<p>They types of analysis performed during a repository analysis or a pull request review. You can specify either <code>Security</code>, <code>CodeQuality</code>, or both.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeReviewType) -> dict:
    out: dict = {}
    import capo_codeguru_reviewer.types.repository_analysis

    out["RepositoryAnalysis"] = (
        capo_codeguru_reviewer.types.repository_analysis._serialize_json(
            value["repository_analysis"]
        )
    )
    if "analysis_types" in value:
        import capo_codeguru_reviewer.types.analysis_types

        out["AnalysisTypes"] = (
            capo_codeguru_reviewer.types.analysis_types._serialize_json(
                value["analysis_types"]
            )
        )
    return out
