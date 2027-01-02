"""Generated from Smithy shape ``com.amazonaws.ec2#DisableApplicationStatusCheckSuppressionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.successful_suppression_response_set
    import capo_ec2.types.unsuccessful_suppression_response_set


class DisableApplicationStatusCheckSuppressionResult(TypedDict, closed=True):
    successful_results: NotRequired[
        "capo_ec2.types.successful_suppression_response_set.SuccessfulSuppressionResponseSet"
    ]
    """<p>The instances for which suppression was successfully disabled.</p>"""
    unsuccessful_results: NotRequired[
        "capo_ec2.types.unsuccessful_suppression_response_set.UnsuccessfulSuppressionResponseSet"
    ]
    """<p>The instances for which suppression failed to be disabled.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DisableApplicationStatusCheckSuppressionResult:
    out: DisableApplicationStatusCheckSuppressionResult = {}  # type: ignore[typeddict-item]
    child_successful_results = el.find("successfulResultSet")
    if child_successful_results is not None:
        import capo_ec2.types.successful_suppression_response_set

        out["successful_results"] = (
            capo_ec2.types.successful_suppression_response_set._deserialize_ec2_query(
                child_successful_results
            )
        )
    child_unsuccessful_results = el.find("unsuccessfulResultSet")
    if child_unsuccessful_results is not None:
        import capo_ec2.types.unsuccessful_suppression_response_set

        out["unsuccessful_results"] = (
            capo_ec2.types.unsuccessful_suppression_response_set._deserialize_ec2_query(
                child_unsuccessful_results
            )
        )
    return out
