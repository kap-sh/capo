"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeTestExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.test_execution_api_mode
    import capo_lex_models_v2.types.test_execution_modality
    import capo_lex_models_v2.types.test_execution_status
    import capo_lex_models_v2.types.test_execution_target
    import capo_lex_models_v2.types.timestamp


class DescribeTestExecutionResponse(TypedDict, closed=True):
    test_execution_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The execution Id for the test set execution.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The execution creation date and time for the test set execution.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time of the last update for the execution.</p>"""
    test_execution_status: NotRequired[
        "capo_lex_models_v2.types.test_execution_status.TestExecutionStatus"
    ]
    """<p>The test execution status for the test execution.</p>"""
    test_set_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The test set Id for the test set execution.</p>"""
    test_set_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The test set name of the test set execution.</p>"""
    target: NotRequired[
        "capo_lex_models_v2.types.test_execution_target.TestExecutionTarget"
    ]
    """<p>The target bot for the test set execution details.</p>"""
    api_mode: NotRequired[
        "capo_lex_models_v2.types.test_execution_api_mode.TestExecutionApiMode"
    ]
    """<p>Indicates whether we use streaming or non-streaming APIs are used for the test set execution. For streaming, <code>StartConversation</code> Amazon Lex Runtime API is used. Whereas for non-streaming, <code>RecognizeUtterance</code> and <code>RecognizeText</code> Amazon Lex Runtime API is used.</p>"""
    test_execution_modality: NotRequired[
        "capo_lex_models_v2.types.test_execution_modality.TestExecutionModality"
    ]
    """<p>Indicates whether test set is audio or text.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>Reasons for the failure of the test set execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTestExecutionResponse:
    out: DescribeTestExecutionResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    return out
