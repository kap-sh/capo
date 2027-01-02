"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksContentFilterResultEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_content_filter_category


class GuardrailChecksContentFilterResultEntry(TypedDict, closed=True):
    category: "capo_bedrock_runtime.types.guardrail_checks_content_filter_category.GuardrailChecksContentFilterCategory"
    """<p>The content filter category that was evaluated.</p>"""
    severity_score: "float"
    """<p>The severity score for the category, ranging from 0.0 to 1.0. Higher values indicate greater severity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailChecksContentFilterResultEntry:
    out: GuardrailChecksContentFilterResultEntry = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_bedrock_runtime.types.guardrail_checks_content_filter_category

        out["category"] = (
            capo_bedrock_runtime.types.guardrail_checks_content_filter_category._deserialize_json(
                data["category"]
            )
        )
    else:
        import typing

        out["category"] = typing.cast(
            "capo_bedrock_runtime.types.guardrail_checks_content_filter_category.GuardrailChecksContentFilterCategory",
            "",
        )
    if data.get("severityScore") is not None:
        out["severity_score"] = float(data["severityScore"])
    else:
        out["severity_score"] = 0.0
    return out
