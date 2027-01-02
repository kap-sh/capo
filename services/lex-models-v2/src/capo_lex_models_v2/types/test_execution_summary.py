"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.test_execution_api_mode
    import capo_lex_models_v2.types.test_execution_modality
    import capo_lex_models_v2.types.test_execution_status
    import capo_lex_models_v2.types.test_execution_target
    import capo_lex_models_v2.types.timestamp


class TestExecutionSummary(TypedDict, closed=True):
    test_execution_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test execution.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the test execution was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the test execution was last updated.</p>"""
    test_execution_status: NotRequired[
        "capo_lex_models_v2.types.test_execution_status.TestExecutionStatus"
    ]
    """<p>The current status of the test execution.</p>"""
    test_set_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test set used in the test execution.</p>"""
    test_set_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the test set used in the test execution.</p>"""
    target: NotRequired[
        "capo_lex_models_v2.types.test_execution_target.TestExecutionTarget"
    ]
    """<p>Contains information about the bot used for the test execution..</p>"""
    api_mode: NotRequired[
        "capo_lex_models_v2.types.test_execution_api_mode.TestExecutionApiMode"
    ]
    """<p>Specifies whether the API mode for the test execution is streaming or non-streaming.</p>"""
    test_execution_modality: NotRequired[
        "capo_lex_models_v2.types.test_execution_modality.TestExecutionModality"
    ]
    """<p>Specifies whether the data used for the test execution is written or spoken.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestExecutionSummary:
    out: TestExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("testExecutionId") is not None:
        out["test_execution_id"] = data["testExecutionId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("testExecutionStatus") is not None:
        import capo_lex_models_v2.types.test_execution_status

        out["test_execution_status"] = (
            capo_lex_models_v2.types.test_execution_status._deserialize_json(
                data["testExecutionStatus"]
            )
        )
    if data.get("testSetId") is not None:
        out["test_set_id"] = data["testSetId"]
    if data.get("testSetName") is not None:
        out["test_set_name"] = data["testSetName"]
    if data.get("target") is not None:
        import capo_lex_models_v2.types.test_execution_target

        out["target"] = (
            capo_lex_models_v2.types.test_execution_target._deserialize_json(
                data["target"]
            )
        )
    if data.get("apiMode") is not None:
        import capo_lex_models_v2.types.test_execution_api_mode

        out["api_mode"] = (
            capo_lex_models_v2.types.test_execution_api_mode._deserialize_json(
                data["apiMode"]
            )
        )
    if data.get("testExecutionModality") is not None:
        import capo_lex_models_v2.types.test_execution_modality

        out["test_execution_modality"] = (
            capo_lex_models_v2.types.test_execution_modality._deserialize_json(
                data["testExecutionModality"]
            )
        )
    return out
