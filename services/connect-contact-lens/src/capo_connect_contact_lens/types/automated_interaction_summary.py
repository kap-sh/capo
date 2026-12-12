"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#AutomatedInteractionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.automated_interaction_summary_content
    import capo_connect_contact_lens.types.automated_interaction_summary_failure_code
    import capo_connect_contact_lens.types.automated_interaction_summary_status


class AutomatedInteractionSummary(TypedDict, closed=True):
    content: NotRequired[
        "capo_connect_contact_lens.types.automated_interaction_summary_content.AutomatedInteractionSummaryContent"
    ]
    """<p>The content of the summary.</p>"""
    status: NotRequired[
        "capo_connect_contact_lens.types.automated_interaction_summary_status.AutomatedInteractionSummaryStatus"
    ]
    """<p>Whether the summary was successfully COMPLETED or FAILED to be generated.</p>"""
    failure_code: NotRequired[
        "capo_connect_contact_lens.types.automated_interaction_summary_failure_code.AutomatedInteractionSummaryFailureCode"
    ]
    """<p>If the summary failed to be generated, one of the following failure codes occurs:</p> <ul> <li> <p> <code>QUOTA_EXCEEDED</code>: The number of concurrent analytics jobs reached your service quota.</p> </li> <li> <p> <code>INSUFFICIENT_CONVERSATION_CONTENT</code>: The automated interaction did not have enough content to generate a summary.</p> </li> <li> <p> <code>FAILED_SAFETY_GUIDELINES</code>: The generated summary cannot be provided because it failed to meet system safety guidelines.</p> </li> <li> <p> <code>INVALID_ANALYSIS_CONFIGURATION</code>: This code occurs when, for example, you're using a <a href="https://docs.aws.amazon.com/connect/latest/adminguide/supported-languages.html#supported-languages-contact-lens">language</a> that isn't supported by generative AI-powered summaries. </p> </li> <li> <p> <code>INTERNAL_ERROR</code>: Internal system error.</p> </li> <li> <p> <code>CRIS_ONLY_FEATURE</code>: The summary requires cross-Region inference, which is not enabled for your instance.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: AutomatedInteractionSummary) -> dict:
    out: dict = {}
    if "content" in value:
        out["Content"] = value["content"]
    if "status" in value:
        import capo_connect_contact_lens.types.automated_interaction_summary_status

        out["Status"] = (
            capo_connect_contact_lens.types.automated_interaction_summary_status.serialize_json(
                value["status"]
            )
        )
    if "failure_code" in value:
        import capo_connect_contact_lens.types.automated_interaction_summary_failure_code

        out["FailureCode"] = (
            capo_connect_contact_lens.types.automated_interaction_summary_failure_code.serialize_json(
                value["failure_code"]
            )
        )
    return out


def deserialize_json(data: dict) -> AutomatedInteractionSummary:
    out: AutomatedInteractionSummary = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Status") is not None:
        import capo_connect_contact_lens.types.automated_interaction_summary_status

        out["status"] = (
            capo_connect_contact_lens.types.automated_interaction_summary_status.deserialize_json(
                data["Status"]
            )
        )
    if data.get("FailureCode") is not None:
        import capo_connect_contact_lens.types.automated_interaction_summary_failure_code

        out["failure_code"] = (
            capo_connect_contact_lens.types.automated_interaction_summary_failure_code.deserialize_json(
                data["FailureCode"]
            )
        )
    return out
